"""Animation blocking for one hanging span in the XZ plane (Z up, metres).
For art direction, not engineering. Parabolic approximation with fixed supports,
no wind, elasticity, moving load deformation, or machinery design calculations.
"""
from math import asinh, atan, atan2, cos, hypot, isfinite, sin
from typing import NamedTuple


class Axles(NamedTuple):
    x: float
    z: float
    pitch_y: float
    contacts: tuple  # Cable parameters where both rollers bear, in world X.


def checked(*values):
    if not all(isfinite(v) for v in values):
        raise ValueError('finite coordinates required')


class Span:
    def __init__(self, start, end, dip):
        """dip is vertical distance below the straight chord at its midpoint."""
        x0, z0 = start
        x1, z1 = end
        checked(x0, z0, x1, z1, dip)
        if x0 >= x1 or dip < 0:
            raise ValueError('use increasing X and non-negative dip')
        self.x0, self.x1, self.z0 = x0, x1, z0
        self.grade = (z1 - z0) / (x1 - x0)
        self.bend = 4 * dip / (x1 - x0)**2
        checked(self.grade, self.bend)

    def z(self, x):
        if not self.x0 <= x <= self.x1:
            raise ValueError('position outside the span')
        return self.z0 + (x - self.x0) * (self.grade + self.bend * (x - self.x1))

    def slope(self, x):
        self.z(x)
        return self.grade + self.bend * ((x - self.x0) + (x - self.x1))

    def length(self, a, b):
        """Signed distance along the cable, positive towards increasing X."""
        u, v = self.slope(a), self.slope(b)
        if abs(u - v) < 1.e-6:
            return (b - a) * hypot(1, (u + v) * .5)
        def primitive(t):
            return t * hypot(1, t) + asinh(t)
        return (primitive(v) - primitive(u)) / (4 * self.bend)

    def _offset(self, gap):
        checked(gap)
        if gap < 0 or 2 * self.bend * gap >= 1:
            raise ValueError('offset invalid or too large for this bend')

    def rotate(self, a, b, radius, rope=0.):
        """World rotation around +Y for rolling above the line. Subtract parent delta."""
        checked(radius, rope)
        if radius <= 0 or rope < 0:
            raise ValueError('invalid roller or cable radius')
        self._offset(radius + rope)
        turn = atan(self.slope(b)) - atan(self.slope(a))
        return (self.length(a, b) - (radius + rope) * turn) / radius

    def carriage(self, x, spacing, gap, height=0.):
        """Fit two rigid axles at local X ±spacing/2 and local Z height.
        gap = roller radius + rope radius. x centres the contact parameters.
        The returned transform is the parent pose, not either contact point.
        """
        checked(x, spacing, height)
        self._offset(gap)
        if spacing <= 0 or not self.x0 < x < self.x1:
            raise ValueError('invalid axle spacing or centre')
        def centre(u):
            m = self.slope(u)
            n = gap / hypot(1, m)
            return u - m*n, self.z(u) + n
        def pair(h):
            a, b = max(self.x0, x-h), min(self.x1, x+h)
            p, q = centre(a), centre(b)
            return p, q, hypot(q[0]-p[0], q[1]-p[1]), (a, b)
        lo, hi = 0., min(x-self.x0, self.x1-x)
        if pair(hi)[2] + 1.e-10 < spacing:
            raise ValueError('insufficient track for both rollers')
        for _ in range(52):
            mid = (lo + hi) * .5
            if pair(mid)[2] < spacing:
                lo = mid
            else:
                hi = mid
        p, q, distance, contacts = pair(hi)
        if abs(distance - spacing) > 1.e-8:
            raise ValueError('unresolved axle contacts')
        pitch = atan2(p[1]-q[1], q[0]-p[0])
        return Axles((p[0]+q[0])*.5 - height*sin(pitch),
                     (p[1]+q[1])*.5 - height*cos(pitch), pitch, contacts)
