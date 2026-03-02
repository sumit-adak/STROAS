import networkx as nx

def tsp_approx(G):
    return nx.approximation.traveling_salesman_problem(G)