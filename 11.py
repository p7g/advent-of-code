import networkx as nx

from aoc import *


def paths(G, src, dest):
    paths = defaultdict(int, {src: 1})
    for node in nx.topological_sort(G):
        for succ in G.successors(node):
            paths[succ] += paths[node]
    return paths[dest]


G = nx.DiGraph(
    (from_, to)
    for from_, tos in map(methodcaller("split", ": ", 1), data.splitlines())
    for to in tos.split()
)

print(paths(G, "you", "out"))
print(
    paths(G, "svr", "fft") * paths(G, "fft", "dac") * paths(G, "dac", "out")
    + paths(G, "svr", "dac") * paths(G, "dac", "fft") * paths(G, "fft", "out")
)
