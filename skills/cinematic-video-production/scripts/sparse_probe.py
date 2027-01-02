"""Two-second pinhole test. Synthetic 3D box with a hidden back, no model or media required."""
import argparse
import json
import math
import time


def right_edge(angle, depth, radius=6.0, focal=1200.0):
    """Distance in pixels to the silhouette. Front at z=0, back at z=-depth."""
    a = math.radians(angle)
    s, c = math.sin(a), math.cos(a)
    return max(focal * (x*c - z*s) / (radius - x*s - z*c)
               for x in (-1, 1) for z in (0, -depth))


def probe(true_depth=1.8, guess=0.6, error_px=2.0):
    # Known pose, optics and front scale. Fit at 35 degrees only, never on the 65-degree view.
    measured = right_edge(35, true_depth) + error_px
    at_front = abs(right_edge(0, true_depth) - right_edge(0, guess))
    fitted = min((i/1000 for i in range(100, 3501)),
                 key=lambda d: abs(right_edge(35, d) - measured))
    rows = []
    for name, depth in [('front_only', guess), ('plus_35deg', fitted)]:
        errors = [abs(right_edge(65*i/47, depth) - right_edge(65*i/47, true_depth))
                  for i in range(48)]
        rows.append(dict(test=name, depth=depth, max_px=round(max(errors), 3),
                         over_5px=sum(e > 5 for e in errors), held_out_65px=round(errors[-1], 3)))
    return dict(true_depth=true_depth, front_error_px=at_front, side_bias_px=error_px, trials=rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--side-bias-px', type=float, default=2)
    args = parser.parse_args()
    if not math.isfinite(args.side_bias_px):
        parser.error('finite side bias required')
    start = time.perf_counter()
    result = probe(error_px=args.side_bias_px)
    print(json.dumps(dict(sample_count=48, fps=24, radius=6, focal_px=1200,
                          elapsed_ms=round((time.perf_counter()-start)*1000, 3),
                          **result), indent=2))
