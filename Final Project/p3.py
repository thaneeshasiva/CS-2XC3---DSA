from abc import abstractmethod 
# use directed weighted graph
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
            # self.graph[end].append(start)
        self.weights[(start, end)] = w
        # self.weights[(end, start)] = w
        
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
    
    def get_nodes(self): 
        return self.graph.keys()

class HeuristicGraph(WeightedGraph):
    def __init__(self, heuristic: dict[int, float]):
        self.heuristic = heuristic
    
    def get_heuristic(self) -> dict[int, float]:
        return self.heuristic
    
class SPAlgorithm:
    def __init__(self):
        pass
    @abstractmethod
    def calc_sp(graph: Graph, source: int, dest: int) -> float: 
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
 
    
#create two all-pair shortest algorithms: one for positive edge weights and negative weights
#find distance(u, v) and previous(u, v) which represents the second to last vertex
def init_d(G: WeightedGraph):
    n = G.get_num_of_nodes()
    # Initialize distance and previous matrices
    d = [[float("inf") for j in range(n)] for i in range(n)]
    previous = [[None for j in range(n)] for i in range(n)]
    # Fill in the distance and previous matrices
    for i in range(n):
        for j in range(n):
            if G.is_connected(i, j):
                d[i][j] = G.w(i, j)
                previous[i][j] = i
        # Fill in the diagonal with 0s
        d[i][i] = 0
        previous[i][i] = None
    return d, previous


# all pairs shortest path algorithm for directed weighted graphs
# the idea is to run a single-source algorithm for each vertex in the graph
# for positive edge weights, create all_pairs_dijkstra
class AllPairsDijkstra(SPAlgorithm):
    def __init__(self):
        pass

    def calc_sp(self, graph: WeightedGraph, source: int, d: list, previous: list):
        def helper_dijkstra(G: WeightedGraph, source: int, d: list, previous: list):
            # initialize distance and previous matrices
            n = G.get_num_of_nodes()
            dist = [float("inf") for i in range(n)]
            prev = [None for i in range(n)]
            dist[source] = 0
            Q = []
            for node in G.get_nodes():
                Q.append(node)
            # Main dijkstra algorithm
            while len(Q) > 0:
                u = Q[0]
                for i in range(len(Q)):
                    if dist[Q[i]] < dist[u]:
                        u = Q[i]
                Q.remove(u)
                
                for v in G.get_adj_nodes(u):
                    if v in Q:
                        if (dist[u] + G.w(u, v)) < dist[v]:
                            dist[v] = (dist[u] + G.w(u, v))
                            prev[v] = u

            # Update the distance and previous matrices
            for i in range(n):
                d[source][i] = dist[i]
                previous[source][i] = prev[i]

        n = graph.get_num_of_nodes()
        d, previous = init_d(graph)

        # Main dijkstra algorithm
        for i in range(n):
            helper_dijkstra(graph, i, d, previous)

        return d, previous

# for negative weights, create all_pairs_bellman_ford
class AllPairsBellmanFord(SPAlgorithm):
    def __init__(self):
        pass
    
    def calc_sp(self, graph: WeightedGraph, source: int, d: list, previous: list):
        def helper_bellman_ford(G: WeightedGraph, source: int, d: list, previous: list):
            n = G.get_num_of_nodes()
            dist = [float("inf") for i in range(n)]
            prev = [None for i in range(n)]
            dist[source] = 0

            # Relax edges n-1 times
            for _ in range(n - 1):
                for u in G.get_nodes():
                    for v in G.get_adj_nodes(u):
                        if dist[u] + G.w(u, v) < dist[v]:
                            dist[v] = (dist[u] + G.w(u, v))
                            prev[v] = u
            # detect negative cycles
            for u in G.get_nodes():
                for v in G.get_adj_nodes(u):
                    if dist[u] + G.w(u,v) < dist[v]:
                        print("A negative cycle exists")
                        return False
            # update the distance and previous matrices
            for i in range(n):
                d[source][i] = dist[i]
                previous[source][i] = prev[i]

        n = graph.get_num_of_nodes()
        d, previous = init_d(graph)

        # Main bellman-ford algorithm
        for i in range(n):
            if helper_bellman_ford(graph, i, d, previous):
                continue

        return d, previous


# test all_pairs_dijkstra and all_pairs_bellman_ford
graph = WeightedGraph()

graph.add_node(0)
graph.add_node(1)
graph.add_node(2)
graph.add_node(3)

edges = [(0, 1, 15),
        (1, 2, 0),
        (2, 3, 5),
        (3, 0, 10)
        ]

for e in edges:
    graph.add_edge(e[0],e[1],e[2])

all_pairs = AllPairsDijkstra()
d, prev = all_pairs.calc_sp(graph, 0, [], [])


G2 = WeightedGraph()

G2.add_node(0)
G2.add_node(1)
G2.add_node(2)
G2.add_node(3)
G2.add_edge(0, 1, 1)
G2.add_edge(1, 2, -2)
G2.add_edge(2, 3, 3)
G2.add_edge(0, 3, 10)

all_pairs = AllPairsBellmanFord()
d2, prev2 = all_pairs.calc_sp(G2, 0, [], [])

print("Distance matrix:\n", d)
print("Previous matrix:\n", prev)