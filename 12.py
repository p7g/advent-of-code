from aoc import *

*presents, regions_str = data.split("\n\n")
presents = [tuple(tuple(l) for l in p.splitlines()[1:]) for p in presents]
regions = []
for line in regions_str.splitlines():
    dims, present_counts = line.split(": ")
    dims = Pt(*map(int, dims.split("x", 1)))
    present_counts = list(map(int, present_counts.split()))
    regions.append((dims, present_counts))

definitely_doesnt_fit = 0
definitely_fits = 0
unknown = 0
for (w, h), present_req in regions:
    if (w // 3) * (h // 3) >= sum(present_req):
        definitely_fits += 1
    elif w * h < sum(
        (c == "#") * n
        for id_, n in enumerate(present_req)
        for p, c in pts(presents[id_])
    ):
        definitely_doesnt_fit += 1
    else:
        unknown += 1

assert unknown == 0
print(definitely_fits)
