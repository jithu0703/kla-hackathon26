import json
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, RegularPolygon

with open("./input/Milestone1_input.json", "r") as f:
    content = json.load(f)

test1 = content[0]
side = test1['side']
care_areas = test1['care_areas']
care_areas = np.array(care_areas)
# x_min = np.min(care_areas[:, 0])
# x_max = np.max(care_areas[:, 0] + care_areas[:, 2])
# y_min = np.min(care_areas[:, 1])
# y_max = np.max(care_areas[:, 1] + care_areas[:, 3])
# w = x_max - x_min
# h = y_max - y_min

hex = (care_areas[0][0]+side/2, care_areas[0][1]+np.sqrt(3)*side/2)
hexes = np.array()
cols = np.ceil(care_areas[0][2]/(1.5*side))
rows = np.ceil(care_areas[0][3]/(np.sqrt(3)*side))
shift1 = np.array([3*side/2, -np.sqrt(3)*side/2])
shift2 = np.array([3*side/2, np.sqrt(3)*side/2])
shiftu = np.array([0, np.sqrt(3)*side])
for j in range(int(rows)):
    hex = hex + shiftu
    hexes = np.vstack((hexes, hex))
    f = 1
    for i in range(1, int(cols)):
        if f:
            hex_1 = hexes[-1] + shift1
            f = f-1
        else:
            hex_1 = hexes[-1] + shift2
            f = f+1
        hexes = np.vstack((hexes, hex_1))
    

print(hexes)

fig = plt.figure()

ax = fig.add_subplot(111)
ax.add_patch(Rectangle((care_areas[0][0], care_areas[0][1]),
                        care_areas[0][2], care_areas[0][3],
                        fc=(0,0,1, 0.5), ec=(0,0,1,1)) )

for i in hexes:
    ax.add_patch(RegularPolygon((i[0], i[1]),
                                numVertices=6,
                                radius=side,
                                facecolor='green',
                                alpha=0.5,
                                edgecolor='k',
                                orientation=np.deg2rad(90)))
plt.xlim([care_areas[0][0]-10, care_areas[0][0] + care_areas[0][2]+100])
plt.ylim([care_areas[0][1]-10, care_areas[0][1] + care_areas[0][3]+100])
plt.show()