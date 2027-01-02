"""Exact support over a rectangular, triangulated heightfield (Z up).

Call bounds() again on the *final* geometry, after grading and erosion. The
diagonal of every cell runs from (x1,y0) to (x0,y1), not the other way.
Python stdlib only. Coordinates in scene units. No out-of-bounds clamping.
"""
from bisect import bisect_right, bisect_left
from math import isfinite, sin, cos, hypot


def rectangle(x, y, width, depth, yaw=0.0):
    """Four corners in order. Yaw is in radians, width along local +X."""
    if min(width, depth) <= 0:
        raise ValueError('positive width and depth required')
    c, s = cos(yaw), sin(yaw)
    return [(x + a*c - b*s, y + a*s + b*c)
            for a, b in ((-width/2, -depth/2), (width/2, -depth/2),
                         (width/2, depth/2), (-width/2, depth/2))]


class Ground:
    def __init__(self, xs, ys, heights):
        self.xs, self.ys = tuple(map(float, xs)), tuple(map(float, ys))
        self.z = heights   # Keep the live grid. Changes to heights are intentional.
        for ax in (self.xs, self.ys):
            if len(ax) < 2 or not all(map(isfinite, ax)) or any(
                    a >= b for a, b in zip(ax, ax[1:])):
                raise ValueError('axes must be finite and strictly increasing')
        if len(heights) != len(ys) or any(len(r) != len(xs) for r in heights):
            raise ValueError('expected heights[row of y][column of x]')

    @staticmethod
    def _index(ax, x):
        if not ax[0] <= x <= ax[-1]:
            raise ValueError('foundation outside the heightfield')
        return min(len(ax)-2, bisect_right(ax, x)-1)

    def at(self, x, y):
        """Piecewise linear, exactly the two triangles, not a bilinear patch."""
        i, j = self._index(self.xs, x), self._index(self.ys, y)
        u = (x-self.xs[i]) / (self.xs[i+1]-self.xs[i])
        v = (y-self.ys[j]) / (self.ys[j+1]-self.ys[j])
        a, b = float(self.z[j][i+1]), float(self.z[j+1][i])
        if u+v <= 1:
            h = (1-u-v)*float(self.z[j][i]) + u*a + v*b
        else:
            h = (u+v-1)*float(self.z[j+1][i+1]) + (1-v)*a + (1-u)*b
        if not isfinite(h):
            raise ValueError('non-finite ground height')
        return float(h)

    def bounds(self, corners):
        """Min and max over a convex footprint, including interior summits.

        A piecewise planar surface is extreme at a corner, a contained grid
        vertex or a crossing of an outline edge and a triangle edge. Walking
        the outline by cells also handles slanted foundations on uneven grids.
        """
        poly = [(float(x), float(y)) for x, y in corners]
        if len(poly) < 3:
            raise ValueError('provide a convex footprint in perimeter order')
        edges = list(zip(poly, poly[1:]+poly[:1]))
        cross = lambda a, b, x, y: (b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0])
        signs = {cross(a, b, x, y) > 0 for a, b in edges for x, y in poly
                 if abs(cross(a,b,x,y)) > 1.e-10}
        if len(signs) != 1 or any(hypot(a[0]-b[0],a[1]-b[1]) < 1e-10 for a,b in edges):
            raise ValueError('invalid or non-convex footprint')
        sign = 1 if signs.pop() else -1
        values = [self.at(x,y) for x,y in poly]
        xs, ys = self.xs, self.ys
        def inner(axis, a, b):
            return axis[bisect_right(axis,min(a,b)):bisect_left(axis,max(a,b))]
        xx, yy = zip(*poly)
        for x in inner(xs,min(xx),max(xx)):
            for y in inner(ys,min(yy),max(yy)):
                if all(sign*cross(a,b,x,y) >= -1e-10 for a,b in edges):
                    values.append(self.at(x,y))
        for (x,y), (ex,ey) in edges:
            dx, dy = ex-x, ey-y
            t = [0.,1.]
            t.extend((a-x)/dx for a in inner(xs,x,ex))
            t.extend((a-y)/dy for a in inner(ys,y,ey))
            t.sort()
            values.extend(self.at(x+dx*q,y+dy*q) for q in t[1:-1])
            for start,end in zip(t,t[1:]):
                mid = (start+end)/2
                i = self._index(xs,x+dx*mid)
                j = self._index(ys,y+dy*mid)
                w, h = xs[i+1]-xs[i], ys[j+1]-ys[j]
                slope = dx/w + dy/h
                if abs(slope) > 1e-12:
                    u = (1.-(x-xs[i])/w-(y-ys[j])/h)/slope
                    if start < u < end:
                        values.append(self.at(x+dx*u,y+dy*u))
        return min(values), max(values)

    def inspect(self, corners, bottom, floor, tolerance=1.e-5):
        """A solid continuous plinth. A pass says nothing about its shadow."""
        if not all(map(isfinite,(bottom,floor,tolerance))) or bottom>floor or tolerance<0:
            raise ValueError('invalid foundation range or tolerance')
        lo, hi = self.bounds(corners)
        gap = max(0.,float(bottom)-lo)
        buried = max(0.,hi-float(floor))
        return dict(low=lo, high=hi, relief=hi-lo, gap=gap, buried=buried,
                    supported=(gap <= tolerance and buried <= tolerance))


if __name__ == '__main__':
    g = Ground([-1,0,1], [-1,0,1], [[0,0,0],[0,5,0],[0,0,0]])
    assert g.at(-.5,-.5) == 0 and g.at(.5,-.5) == 2.5
    assert g.bounds(rectangle(0,0,2,2)) == (0,5)
    p = rectangle(0,0,1.4,.7,.39)
    assert g.inspect(p,-1,5)['supported']
    assert not g.inspect(p,4,6)['supported']
    assert not g.inspect(p,-1,4)['supported']
    print('Ground: both triangles, interior peak, rotated footprint, gap and burial verified')
