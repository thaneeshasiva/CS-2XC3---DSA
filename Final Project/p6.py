from abc import abstractmethod 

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