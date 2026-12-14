import json
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, RegularPolygon
import math
from collections import defaultdict
from intersection_check import hex_intersect

with open("./input/Milestone1_input.json", "r") as f:
    content = json.load(f)

def hexagons_c(care_area, valid_areas, side):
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
            valid = [hex_intersect(cx, cy, a[0], a[1], a[0]+a[2], a[1]+a[3], side) for a in valid_areas]
            if any(valid):
                hexes.append([cx, cy])
                print("hihhhhhhhhhhhhhhhhhhhhh")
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

def clusterable(x, y, side):
    b1 = abs(x[1]+x[3]-y[1])<2*side or abs(x[1]-y[1]+y[3])<2*side
    b2 = abs(x[1]+x[3]-y[1])<2*side or abs(x[1]-y[1]+y[3])<2*side
    return b1 and b2

def cluster_cas(care_areas, side):
    ca_cluster = defaultdict(list)
    for i in care_areas:
        for cluster in ca_cluster:
            if any([clusterable(i, c, side) for c in ca_cluster[cluster]]):
                ca_cluster[cluster].append(i)
                break
        ca_cluster[len(ca_cluster)].append(i)

    cluster_areas = {}
    for cluster in ca_cluster:
        clust = np.array(ca_cluster[cluster])
        if len(clust)>1:
            x_min = np.min(clust[:, 0])
            x_max = np.max(clust[:, 0])
            y_min = np.min(clust[:, 1])
            y_max = np.max(clust[:, 1])
            cluster_areas[(x_min, y_min, x_max-x_min, y_max-y_min)] = ca_cluster[cluster]
        else:
            clust = clust[0]
            cluster_areas[(clust[0], clust[1], clust[2], clust[3])] = ca_cluster[cluster]
    return cluster_areas


output = []
test = content[0]
# for test in content:
#     side = test['side']
#     care_areas = np.array(test['care_areas'])
#     clusters = cluster_cas(care_areas, side)
#     op = []
#     for i in clusters:
#         op = list(hexagons_c(i, clusters[i], side))
#         print(i, clusters[i], op )
#     output.append(op)

# json_str = json.dumps(output)
# with open('./output/output_m1.json', 'w+') as f:
#     f.write(json_str)

side = test['side']
care_areas = np.array(test['care_areas'])
clusters = cluster_cas(care_areas, side)
op = []
for i in clusters:
    op = list(hexagons_c(i, clusters[i], side))
    print(i, clusters[i], op )


