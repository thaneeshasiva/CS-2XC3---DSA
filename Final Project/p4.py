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
    def calc_sp(graph: Graph, source: int, dest: int, heuristic) -> float: 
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

class Item: 
    def __init__(self, key: any, value: int):
        self.key = key # f_score
        self.value = value # node 
    
class MinHeap:
    def __init__(self, items: list[Item]):
        self.items = items 
        self.length = len(items)
        self.build()

        self.map = {}
        for i in range(self.length): 
            self.map[self.items[i].value] = i 
    
    def left_index(self, index: int) -> int: 
        return 2 * (index + 1) - 1
    
    def right_index(self, index: int) -> int: 
        return 2 * (index + 1)
    
    def parent_index(self, index: int) -> int: 
        return (index - 1) // 2
    
    def heapify(self, index: int): 
        min_index = index 

        if self.left_index(index) < self.length and self.items[self.left_index(index)].key < self.items[index].key:
            min_index = self.left_index(index)

        if self.right_index(index) < self.length and self.items[self.right_index(index)].key < self.items[min_index].key: 
            min_index = self.right_index(index)
        
        if min_index != index:
           self.items[index], self.items[min_index] = self.items[min_index], self.items[index]

           self.map[self.items[index].value] = index
           self.map[self.items[min_index].value] = min_index 

           self.heapify(min_index)
        
    def build(self): 
        for i in range(self.length // 2 - 1, -1, -1): 
            self.heapify(i)
    
    def insert(self, item: Item): 
        if len(self.items) == self.length: 
            self.items.append(item)
        else:
            self.items[self.length] = item
        
        self.map[item.value] = self.length 
        self.length += 1
        self.swim_up(self.length - 1)

    def swim_up(self, index: int): 
        while index > 0 and self.items[index].key < self.items[self.parent_index(index)].key: 
            self.items[index], self.items[self.parent_index(index)] = self.items[self.parent_index(index)], self.items[index]

            self.map[self.items[index].value] = index
            self.map[self.items[self.parent_index(index)].value] = self.parent_index(index)
            index = self.parent_index(index) 
        
    def extract_min(self) -> Item: 
        self.items[0], self.items[self.length - 1] = self.items[self.length - 1], self.items[0]

        self.map[self.items[self.length - 1].value] = self.length - 1
        self.map[self.items[0].value] = 0

        min_node = self.items[self.length - 1]
        self.length -= 1
        self.map.pop(min_node.value)
        self.heapify(0)

        return min_node

    def get_values(self): 
        return [item.value for item in self.items]

    def is_empty(self): 
        return self.length == 0

class AStar(SPAlgorithm):
    def __init__(self):
        pass

    def calc_sp(self, graph: WeightedGraph, source, destination, heuristic: Callable[[any], float]):
        # returns the path, stored in came_from hash-map, from source to destination 
        def construct_path(came_from: dict[any, any], source, destination) -> list[any]: 
            current_node = destination
            path = []
            while current_node != source:
                path.insert(0, current_node)
                current_node = came_from[current_node]     
            return path 
        
        # minimum priority-queue that stores discovered nodes 
        open_set = MinHeap([]) 

        # hash-map that maps a node to the node that immediately precedes it on the cheapest path from source
        came_from = {}

        # hash-map that maps a node, n, to the cost of the cheapest path from start to n
        g_score = {}

        # hash-map that maps a node, n, to the g_score[n] + heuristic(n)
        # current best estimation of cheapest path from source to destination through n
        f_score = {}

        # initialize came_from, g_score, f_score, and open_set 
        for node in graph.graph.keys(): 
            came_from[node] = None 
            g_score[node] = float('inf')
            f_score[node] = float('inf')
        g_score[source] = 0
        f_score[source] = heuristic(source)

        open_set.insert(Item(f_score[source], source))

        while not open_set.is_empty(): 
            current = open_set.extract_min().value 

            if current == destination: 
                return (came_from, construct_path(came_from, source, destination)) 
            
            for neighbour in graph.get_adj_nodes(current): 
                # tentative_g_score represents distance from source to neighbour through current 
                tentative_g_score = g_score[current] + graph.w(current, neighbour)
                
                if tentative_g_score < g_score[neighbour]:
                    # this path to neighbour is better than previously recorded paths
                    came_from[neighbour] = current
                    g_score[neighbour] = tentative_g_score
                    f_score[neighbour] = tentative_g_score + heuristic(neighbour)

                    if neighbour not in open_set.get_values(): 
                        open_set.insert(Item(f_score[neighbour], neighbour))

        # open_set is empty, but destination was never reached
        return 0

graph = WeightedGraph()

nodes = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'S']
for node in nodes:
    graph.add_node(node)

graph.add_edge('S', 'A', 4)
graph.add_edge('S', 'B', 10)
graph.add_edge('S', 'C', 11)
graph.add_edge('A', 'B', 8)
graph.add_edge('A', 'D', 5)
graph.add_edge('B', 'D', 15)
graph.add_edge('C', 'D', 8)
graph.add_edge('C', 'F', 2)
graph.add_edge('C', 'E', 20)
graph.add_edge('D', 'H', 16)
graph.add_edge('D', 'I', 20)
graph.add_edge('D', 'F', 1)
graph.add_edge('E', 'G', 19)
graph.add_edge('F', 'G', 13)
graph.add_edge('H', 'I', 1)
graph.add_edge('H', 'J', 2)
graph.add_edge('I', 'J', 5)
graph.add_edge('I', 'K', 13)
graph.add_edge('I', 'G', 3)
graph.add_edge('J', 'K', 7)
graph.add_edge('K', 'G', 16)

heuristic = {'S': 7, 'A': 8, 'B': 6, 'C': 5, 'D': 5, 'E': 3, 'F': 3, 'G': 0, 'H': 7, 'I': 4, 'J': 5, 'K': 3}

def h(n):
    return heuristic[n]

source = 'S'
destination = 'G'

a_star = AStar()
print(a_star.calc_sp(graph, source, destination, h))