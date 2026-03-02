import networkx as nx
import time

def load_graph(filepath):
    G = nx.Graph()
    with open(filepath, 'r') as f:
        lines = f.readlines()
        for line in lines[1:]:
            u, v, w = map(int, line.split())
            G.add_edge(u, v, weight=w)
    return G

def run_dijkstra(G, source):
    start = time.time()
    dist, path = nx.single_source_dijkstra(G, source)
    return dist, time.time() - start

def run_floyd(G):
    start = time.time()
    result = dict(nx.floyd_warshall(G))
    return result, time.time() - start

def run_mst(G):
    start = time.time()
    mst = nx.minimum_spanning_tree(G)
    return mst, time.time() - start

def run_coloring(G):
    return nx.coloring.greedy_color(G)