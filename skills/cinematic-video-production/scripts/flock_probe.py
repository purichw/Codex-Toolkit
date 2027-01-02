"""Synthetic three-second steering ablation, only technical measurements in world units."""
import json
import math
import random
import time


def trial(seed, separation):
    rng = random.Random(seed)
    pos = [[(i%4-1.5)*0.47, (i//4-1.5)*0.47+rng.uniform(-.05,.05)] for i in range(16)]
    vel = [[1.0+rng.uniform(-.2,.2), rng.uniform(-.08,.08)] for _ in pos]
    near, min_gap, radius = 0, 10, 0
    dt = 1/24
    for _ in range(72):
        updated = []
        for i, (x,y) in enumerate(pos):
            ax, ay = 0., 0.
            neighbors = 0
            for j, (u,v) in enumerate(pos):
                if i == j:
                    continue
                dx, dy = u-x, v-y
                gap = max(1e-6, math.hypot(dx,dy))
                if gap > 1.4:
                    continue
                neighbors += 1
                push = separation*max(0., .45-gap)/gap
                ax += dx*(1.6-push) + .8*(vel[j][0]-vel[i][0])
                ay += dy*(1.6-push) + .8*(vel[j][1]-vel[i][1])
            scale = dt/max(1, neighbors)
            updated.append([(vel[i][0]+ax*scale-1)*.965+1, (vel[i][1]+ay*scale)*.965])
        vel = updated
        pos = [[x+u*dt, y+v*dt] for (x,y),(u,v) in zip(pos,vel)]
        center = [sum(axis)/len(pos) for axis in zip(*pos)]
        radius = max(radius, max(math.dist(q,center) for q in pos))
        for i, a in enumerate(pos):
            for b in pos[:i]:
                d = math.dist(a,b)
                near += int(d < .18)
                min_gap = min(min_gap, d)
    return dict(seed=seed, weight=separation, near_pair_frames=near,
                minimum_gap=round(min_gap,4), maximum_radius=round(radius,4))


if __name__ == "__main__":
    t = time.perf_counter()
    # A, B change only repulsion. Seed 73 is a second condition of the same test.
    rows = [trial(seed, k) for seed in (17,73) for k in (0,48)]
    print(json.dumps(dict(fps=24, frames=72, population=16, rows=rows,
                          elapsed_ms=round((time.perf_counter()-t)*1000,3)), indent=2))
