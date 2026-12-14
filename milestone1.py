import json
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, RegularPolygon
import math

with open("./input/Milestone1_input.json", "r") as f:
    content = json.load(f)


def hexagons_c(care_area, side):
    # print(care_area)
    hex = (care_area[0]+side/2, care_area[1]+np.sqrt(3)*side/2)
    hexes = np.array([hex])
    cols = np.ceil(care_area[2]/(1.5*side))
    rows = np.ceil(care_area[3]/(np.sqrt(3)*side))
    shift1 = np.array([3*side/2, -np.sqrt(3)*side/2])
    shift2 = np.array([3*side/2, np.sqrt(3)*side/2])
    shiftu = np.array([0, np.sqrt(3)*side])
    for j in range(int(rows)+1):
        f = 1
        for i in range(1, int(cols)):
            if f:
                hex_1 = hexes[-1] + shift1
                f = f-1
            else:
                hex_1 = hexes[-1] + shift2
                f = f+1
            hexes = np.vstack((hexes, hex_1))
        hex = hex + shiftu
        hexes = np.vstack((hexes, hex))
    hexes = hexes[:-1]
    return hexes

def plot(care_areas, hexes):
    fig = plt.figure()

    ax = fig.add_subplot(111)
    for i in range(len(care_areas)):
        ax.add_patch(Rectangle((care_areas[i][0], care_areas[i][1]),
                                care_areas[i][2], care_areas[i][3],
                                fc=(0,0,1, 0.5), ec=(0,0,1,1)) )

    for i in hexes:
        ax.add_patch(RegularPolygon((i[0], i[1]),
                                    numVertices=6,
                                    radius=side,
                                    facecolor='green',
                                    alpha=0.5,
                                    edgecolor='k',
                                    orientation=np.deg2rad(90)))
    plt.xlim([care_areas[0][0]-10, care_areas[0][0] + care_areas[0][2]+10])
    plt.ylim([care_areas[0][1]-10, care_areas[0][1] + care_areas[0][3]+10])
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
# for care_area in care_areas:
#     op.extend(hexagons_c(care_area, side).tolist())
# op = [[float('{:.6f}'.format(i[0])), float('{:.6f}'.format(i[1]))] for i in op]
# output= op
# print(op)
# plot(care_areas, op)


