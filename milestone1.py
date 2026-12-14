import json
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, RegularPolygon
import math

with open("./input/Milestone1_input.json", "r") as f:
    content = json.load(f)

import json
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, RegularPolygon

def hexagons_c(care_area, side):
    x0, y0, width, height = care_area
    dx = 1.5 * side
    dy = np.sqrt(3) * side

    cols = int(np.ceil(width / dx)) + 1
    rows = int(np.ceil(height / dy)) + 1

    hexes = []
    for c in range(cols):
        cx = x0 + c * dx
        y_offset = (dy / 2) if (c % 2 == 1) else 0
        for r in range(rows):
            cy = y0 + r * dy + y_offset
            hexes.append([cx, cy])

    return np.array(hexes)

def plot(care_areas, hexes, side):
    fig, ax = plt.subplots()
    
    for ca in care_areas:
        ax.add_patch(Rectangle((ca[0], ca[1]), ca[2], ca[3],
                               fc=(0, 0, 1, 0.4), ec=(0, 0, 1, 1)))

    for h in hexes:
        ax.add_patch(RegularPolygon((h[0], h[1]),
                                    numVertices=6,
                                    radius=side,
                                    facecolor='green',
                                    alpha=0.4,
                                    edgecolor='k',
                                    orientation=np.deg2rad(30))) # Flat-topped
    ax.autoscale_view()
    ax.set_aspect('equal')
    plt.show()


output = []
for test in content:
    side = test['side']
    care_areas = test['care_areas']
    op =[]
    for care_area in care_areas:
        op.extend(hexagons_c(care_area, side).tolist())

    output.append(op)

json_str = json.dumps(output)
with open('./output/output_m1.json', 'w+') as f:
    json.dump(output, f)

# test= content[0]
# side = test['side']
# care_areas = test['care_areas']
# op =[]
# # for care_area in care_areas:
# op.extend(hexagons_c(care_areas[0], side).tolist())
# plot([care_areas[0]], op, side)
# output= op
# print(op)
# plot(care_areas, op, side)


