from abc import abstractmethod 
from typing import Callable

import random
import timeit
import matplotlib.pyplot as plt
import numpy as np 

class Graph: 
    def __init__(self):
        pass
    @abstractmethod
    def get_adj_nodes(self, node: int) -> list[int]:
        pass
    @abstractmethod
    def add_node(self, node: int): 
        pass
    @abstractmethod
    def add_edge(self, start: int, end: int, w: float): 
        pass
    @abstractmethod
    def get_num_of_nodes(self) -> int:
        pass
    @abstractmethod
    def w(self, node: int) -> float:
        pass

class WeightedGraph(Graph): 
    def __init__(self):
        self.graph = {}
        self.weights = {}

    def __str__(self):
        return str(self.graph)
    
    def get_adj_nodes(self, node: int) -> list[int]:
        if node in self.graph:
            return self.graph[node]

    def add_node(self, node: int): 
        self.graph[node] = []

    def add_edge(self, start: int, end: int, w: float): 
        if end not in self.graph[start]:
            self.graph[start].append(end)
            self.graph[end].append(start)
        self.weights[(start, end)] = w
        self.weights[(end, start)] = w
        
    def get_num_of_nodes(self) -> int:
        return len(self.graph)

    def is_connected(self, node1: int, node2: int) -> bool:
        for node in self.graph[node1]:
            if node == node2:
                return True
        return False 
    
    def w(node: int) -> float:
        pass
    
    def w(self, node1: int, node2: int) -> float:
        return self.weights[(node1, node2)]

class HeuristicGraph(WeightedGraph):
    def __init__(self, heuristic: dict[int, float]):
        self.heuristic = heuristic
    
    def get_heuristic(self) -> dict[int, float]:
        return self.heuristic
    
class SPAlgorithm:
    def __init__(self):
        pass

    @abstractmethod 
    def calc_sp(graph: Graph, source: int, k: int):
        pass

class ShortPathFinder:
    def __init__(self):
        pass
    @abstractmethod
    def calc_short_path(source: int, dest: int) -> float: 
        pass
    @abstractmethod
    def set_graph(graph: Graph): 
        pass
    @abstractmethod 
    def set_algorithm(self, algorithm: SPAlgorithm): 
        pass

# helper-function to plot run-times of two data sets onto one bar chart
def draw_plot(run_arr1: list[int], run_arr2: list[int], label1: str, label2: str, title: str): 
    x = [(i + 1) for i in range(len(run_arr1))]
    x_axis = np.arange(len(x))
    fig = plt.figure(figsize = (10, 5))

    plt.bar(x_axis - 0.2, run_arr1, 0.4, label = label1)
    plt.bar(x_axis + 0.2, run_arr2, 0.4, label = label2)

    plt.xlabel("Trial")
    plt.ylabel("Running time")
    plt.title(title)
    plt.legend()
    plt.show()

class Dijkstra(SPAlgorithm):
    def __init__(self):
        pass

    def calc_sp(self, graph: WeightedGraph, source: int, k: int):
        def construct_path_map(prev: dict[int, int], source) -> dict[int, list[int]]: 
            path_map = {}
            for destination in prev.keys(): 
                current_node = destination
                current_path = []
                while current_node != source and current_node != None: 
                    current_path.insert(0, current_node)
                    current_node = prev[current_node]
                current_path.insert(0, source)
                path_map[destination] = current_path
            return path_map
    
        # initialize hash-maps for distance, previous node in path, and relaxation count
        dist = {}
        prev = {}
        relaxations = {}
        Q = []

        for node in graph.graph.keys():
            dist[node] = float('inf')
            prev[node] = None
            relaxations[node] = 0
            Q.append(node)
        dist[source] = 0

        while len(Q) > 0:
            u = Q[0]
            for i in range(len(Q)): 
                if dist[Q[i]] < dist[u]:
                    u = Q[i]
            Q.remove(u)

            for v in graph.get_adj_nodes(u):
                if v in Q and relaxations[v] < k:
                    alt = dist[u] + graph.w(u, v)
                    if alt < dist[v]:
                        dist[v] = alt
                        prev[v] = u
                        relaxations[v] += 1
        return (dist, construct_path_map(prev, source))
    
class BellmanFord(SPAlgorithm):
    def __init__(self):
        pass

    def calc_sp(self, graph: WeightedGraph, source: int, k: int):
        def construct_path_map(prev: dict[int, int], source) -> dict[int, list[int]]: 
            path_map = {}
            for destination in prev.keys(): 
                current_node = destination
                current_path = []
                while current_node != source and current_node != None: 
                    current_path.insert(0, current_node)
                    current_node = prev[current_node]
                current_path.insert(0, source)
                path_map[destination] = current_path
            return path_map
        
        dist = {}
        prev = {}
        relaxations = {}

        for node in graph.graph.keys(): 
            dist[node] = float('inf')
            prev[node] = None
            relaxations[node] = 0
        dist[source] = 0

        # relax edges repeatedly 
        for _ in range(graph.get_num_of_nodes() - 1):
            for u in graph.graph.keys():
                for v in graph.get_adj_nodes(u): 
                    if relaxations[v] < k and dist[u] + graph.weights[(u, v)] < dist[v]:
                        dist[v] = dist[u] + graph.weights[(u, v)]
                        prev[v] = u
                        relaxations[v] += 1
        return (dist, construct_path_map(prev, source))

def create_random_graph(nodes: int, edges: int) -> WeightedGraph: 
    assert edges >= nodes - 1
    assert edges <= (nodes * (nodes - 1)) // 2

    graph = WeightedGraph()

    for n in range(nodes): 
        graph.add_node(n + 1)

    counter = 0

    while counter < edges: 
        node1 = random.randint(1, nodes)
        node2 = random.randint(1, nodes) 

        if node1 == node2 or graph.is_connected(node1, node2): 
            continue 
        weight = random.randint(1, 2 * edges) 
        graph.add_edge(node1, node2, weight)

        counter += 1
    return graph 

# Experiment 1: Test Dijkstra's and Bellman-Ford on graphs of varying sizes
def exp_1(): 
    N = 20 # number of trials 
    sizes = [7, 20, 50]
    edges = {n : (n * (n - 1)) // 2 for n in sizes} # maps number of nodes to number of edges; all graphs in testing are equally dense

    d = Dijkstra()
    b = BellmanFord()
    dijkstra_trials = {n : [] for n in sizes}
    bellman_ford_trials = {n : [] for n in sizes}

    for _ in range(N): 
        graphs = {g : create_random_graph(g, edges[g]) for g in sizes}

        for size in sizes:
            start = timeit.default_timer()
            d.calc_sp(graphs[size], 1, size - 1)
            stop = timeit.default_timer()
            dijkstra_trials[size].append(stop - start)

            start = timeit.default_timer()
            b.calc_sp(graphs[size], 1, size - 1)
            stop = timeit.default_timer()
            bellman_ford_trials[size].append(stop - start)        

    # calculate and print average running times per array size 
    dijkstra_avg = {n : np.mean(dijkstra_trials[n]) for n in sizes}
    bellman_ford_avg = {n : np.mean(bellman_ford_trials[n]) for n in sizes}

    print(dijkstra_avg)
    print(bellman_ford_avg)

    # plot charts 
    title = "Dijkstra's vs. Bellman-Ford"
    for size in sizes: 
        draw_plot(dijkstra_trials[size], bellman_ford_trials[size], "Dijkstra's", "Bellman-Ford", str(title + ", Array Size: " + str(size))) 


# Experiment 2: Test Dijkstra's and Bellman-Ford on graphs of varying densities 
def exp_2(): 
    N = 20 
    nodes = 10 
    edges = [(nodes * (nodes - 1)) // n for n in range(6, 1, -2)] # graph density varies from very sparse to very dense 
    
    d = Dijkstra()
    b = BellmanFord()
    dijkstra_trials = {n : [] for n in edges}
    bellman_ford_trials = {n : [] for n in edges}

    for _ in range(N): 
        graphs = {e : create_random_graph(nodes, e) for e in edges}

        for edge in edges: 
            start = timeit.default_timer()
            d.calc_sp(graphs[edge], 1, nodes - 1)
            stop = timeit.default_timer()
            dijkstra_trials[edge].append(stop - start)
        
            start = timeit.default_timer()
            b.calc_sp(graphs[edge], 1, nodes - 1)
            stop = timeit.default_timer()
            bellman_ford_trials[edge].append(stop - start)

    # calculate and print average running times per array density 
    dijkstra_avg = {n : np.mean(dijkstra_trials[n]) for n in edges}
    bellman_ford_avg = {n : np.mean(bellman_ford_trials[n]) for n in edges}

    print(dijkstra_avg)
    print(bellman_ford_avg)

    # plot charts 
    title = "Dijkstra's vs. Bellman-Ford"
    for edge in edges: 
        draw_plot(dijkstra_trials[edge], bellman_ford_trials[edge], "Dijkstra's", "Bellman-Ford", str(title + ", Edges: " + str(edge))) 


# Experiment 3: Test Dijkstra's and Bellman-Ford with different k values 
def exp_3(): 
    N = 20
    nodes = 10
    edges = 25
    relaxations = [1, 5, 9]

    d = Dijkstra()
    b = BellmanFord()
    dijkstra_trials = {n : [] for n in relaxations}
    bellman_ford_trials = {n : [] for n in relaxations}

    for _ in range(N): 
        graph = create_random_graph(nodes, edges)

        for k in relaxations: 
            start = timeit.default_timer()
            d.calc_sp(graph, 1, k)
            stop = timeit.default_timer()
            dijkstra_trials[k].append(stop - start)

            start = timeit.default_timer()
            b.calc_sp(graph, 1, k)
            stop = timeit.default_timer()
            bellman_ford_trials[k].append(stop - start)
    
    # calculate and print average running times per number of relaxations
    dijkstra_avg = {n : np.mean(dijkstra_trials[n]) for n in relaxations}
    bellman_ford_avg = {n : np.mean(bellman_ford_trials[n]) for n in relaxations}

    print(dijkstra_avg)
    print(bellman_ford_avg)

    # plot charts 
    title = "Dijkstra's vs. Bellman-Ford"
    for k in relaxations: 
        draw_plot(dijkstra_trials[k], bellman_ford_trials[k], "Dijkstra's", "Bellman-Ford", str(title + ", Relaxations: " + str(k))) 

exp_1()
exp_2()
exp_3()