import numpy as np

def hex_intersect(cx, cy, r, min_x, min_y, max_x, max_y):
  
    SQRT3 = np.sqrt(3.0)
    eps = 1e-11
    x1 = min_x - cx
    y1 = min_y - cy
    x2 = max_x - cx
    y2 = max_y - cy

    if x2 < -r or x1 > r:
        return False

    half_height = r * SQRT3 * 0.5
    if y2 < -half_height or y1 > half_height:
        return False

    limit = r * SQRT3
    min_proj1 = x1 + SQRT3 * y1
    max_proj1 = x2 + SQRT3 * y2
    if max_proj1 < -limit - eps or min_proj1 > limit + eps:
        return False

    min_proj2 = x1 - SQRT3 * y2
    max_proj2 = x2 - SQRT3 * y1
    if max_proj2 < -limit - eps or min_proj2 > limit + eps:
        return False

    return True
