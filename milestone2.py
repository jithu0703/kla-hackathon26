import json
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, RegularPolygon
import math
from collections import defaultdict
from intersection_check import hex_intersect

with open("./input/Milestone2_input.json", "r") as f:
    content = json.load(f)

def hexagons_c(care_area, valid_areas, side, stage_error):
    x0, y0, width, height = care_area
    dx = 1.5 * side
    dy = np.sqrt(3) * side

    cols = int(np.ceil(width / dx)) + 1
    rows = int(np.ceil(height / dy)) + 1

    hexes = []
    for c in range(cols+1):
        cx = x0 + c * dx
        y_offset = (dy / 2) if (c % 2 == 1) else 0
        for r in range(rows+1):
            cy = y0 + r * dy + y_offset
            valid = [hex_intersect(cx, cy, side, a[0], a[1], a[0]+a[2], a[1]+a[3]) for a in valid_areas]
            if any(valid):
                hexes.append([cx, cy])
                # print("hihhhhhhhhhhhhhhhhhhhhh")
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

def clusterable(r1, r2, side):
    
    dx = max(0, max(r1[0], r2[0]) - min(r1[0] + r1[2], r2[0] + r2[2]))
    dy = max(0, max(r1[1], r2[1]) - min(r1[1] + r1[3], r2[1] + r2[3]))
    return dx < 2 * side and dy < 2 * side

def cluster_cas(care_areas, side):
    ca_cluster = defaultdict(list)
    for i in care_areas:
        for cluster in ca_cluster:
            if any(clusterable(i, c, side) for c in ca_cluster[cluster]):
                ca_cluster[cluster].append(i)
                break
        else:
            ca_cluster[len(ca_cluster)].append(i)

    cluster_areas = {}
    for cluster in ca_cluster:
        clust = np.array(ca_cluster[cluster])
        x_min = np.min(clust[:, 0])
        y_min = np.min(clust[:, 1])
        x_max = np.max(clust[:, 0] + clust[:, 2])
        y_max = np.max(clust[:, 1] + clust[:, 3])
        cluster_areas[(x_min, y_min, x_max - x_min, y_max - y_min)] = ca_cluster[cluster]

    return cluster_areas



output = []
for test in content:
    side = test['side']
    stage_error = test['stage_error']
    care_areas = np.array(test['care_areas'])
    clusters = cluster_cas(care_areas, side-2*stage_error)
    op = []
    for i in clusters:
        op.extend(list(hexagons_c(i, clusters[i], side-2*stage_error, stage_error)))
    output.append(op)
    
class NumpyEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, np.ndarray):
            return obj.tolist()
        if isinstance(obj, np.integer):
            return int(obj)
        if isinstance(obj, np.floating):
            return float(obj)
        return super().default(obj)

json_str = json.dumps(output, cls=NumpyEncoder)

with open('./output/output_m2.json', 'w+') as f:
    f.write(json_str)


# test = content[2]
# side = test['side']
# care_areas = np.array(test['care_areas'])
# clusters = cluster_cas(care_areas, side)
# op = []
# for i in clusters:
#     op = list(hexagons_c(i, clusters[i], side))
#     print(i, '\n', clusters[i], op )
#     print("-----------------------------")

