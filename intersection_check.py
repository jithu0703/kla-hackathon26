import math
from shapely.geometry import Point, Polygon

def make_hexagon(cx, cy, side):
    start_angle = 0 
    
    vertices = []
    for i in range(6):
        angle_rad = math.radians(start_angle + 60 * i)
        x = cx + side * math.cos(angle_rad)
        y = cy + side * math.sin(angle_rad)
        vertices.append((x, y))
        
    return Polygon(vertices)

hexagon = make_hexagon(cx=10, cy=10, r=5, flat_topped=False)

print(hexagon.covers(Point(12, 11)))  # True (inside)
print(hexagon.covers(Point(20, 20)))  # False (outside)

def is_point_on_hexagon(px, py, cx, cy, r, orientation="pointy"):
    """
    Checks if point (px, py) lies inside or on the border of a regular hexagon
    defined by its center (cx, cy) and radius r (center to vertex).
    """
    # Distance from center using symmetry
    dx = abs(px - cx)
    dy = abs(py - cy)
    
    # Swap axes if the hexagon is flat-topped
    dx, dy = dy, dx
        
    # Check bounding box and angled edge
    half_width = r * math.sqrt(3) / 2
    if dx > half_width or dy > r:
        return False
        
    return (r - dy) * math.sqrt(3) >= dx - 1e-9

# --- Example Usage ---
hex_center = (10, 10)
hex_radius = 5  # Your grid's standard hexagon size

print(is_point_on_hexagon(12, 11, *hex_center, hex_radius))  # True
