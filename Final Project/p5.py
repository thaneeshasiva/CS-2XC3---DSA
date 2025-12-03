import pandas as pd 
import math
import numpy as np
import timeit 
from collections import defaultdict
from abc import abstractmethod 
from matplotlib import pyplot as plt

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


excel_file = "C:/Users/bhrav/OneDrive - McMaster University/COMPSCI 2XC3 Final Project/london_stations.csv"
london_stations = pd.read_csv(excel_file)

excel_file2 = "C:/Users/bhrav/OneDrive - McMaster University/COMPSCI 2XC3 Final Project/london_connections.csv"
london_connections = pd.read_csv(excel_file2)

stations_df = pd.read_csv(excel_file)
connections_df = pd.read_csv(excel_file2)

cd = {
    row['id']: (row['latitude'], row['longitude'])
    for _, row in stations_df.iterrows()
}

def line_counter(path, connections_df):
    lines_used = []
    paths_shown = 0  
    for i in range(len(path) - 1):
        u, v = path[i], path[i + 1]
        if paths_shown >= 5:
            break

        print(f"Path from ", u, " to ", v)
        r = connections_df[((connections_df['station1'] == u) & (connections_df['station2'] == v)) | ((connections_df['station1'] == v) & (connections_df['station2'] == u))]
        print(f"Row found: \n", r) 

        if r.empty:
            print(f"No connection")
        else:
            compute_line = r.iloc[0]['line']
            lines_used.append(compute_line)
            print(f"Path found on line ", compute_line)

        paths_shown += 1 
    print("Lines used: ", lines_used)
    return len(set(lines_used)), lines_used

class WeightedGraph(Graph): 
    def __init__(self):
        self.graph = {}
        self.weights = {}

    def is_connected(self, u: int, v: int):
        return v in self.graph.get(u, [])

    def get_adj_nodes(self, node): 
        return self.graph.get(node, [])

    def add_node(self, node): 
        self.graph[node] = []

    def add_edge(self, node1, node2, weight): 
        if node1 not in self.graph:
            self.add_node(node1)
        if node2 not in self.graph:
            self.add_node(node2)

        if node2 not in self.graph[node1]: 
            self.graph[node1].append(node2)
            self.graph[node2].append(node1)

        self.weights[(node1, node2)] = weight
        self.weights[(node2, node1)] = weight

    def w(self, node1, node2): 
        return self.weights.get((node1, node2))

    def get_nodes(self): 
        return self.graph.keys() 

    def get_num_of_nodes(self):
        return len(self.graph)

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


def heuristic_function_haversign(src, dst):
    latitude1, longitude1 = src
    latitude2, longitude2 = dst
    di = math.radians(latitude2 - latitude1)
    a = math.sin(di / 2)**2 + math.cos(math.radians(latitude1)) * math.cos(math.radians(latitude2)) * math.sin((math.radians(longitude2 - longitude1)) / 2)**2
    c = 6371 * (2 * math.atan2(math.sqrt(a), math.sqrt(1 - a)))
    return c

def h(src_id, dst_id):
    return heuristic_function_haversign(cd[src_id], cd[dst_id])

g = WeightedGraph()

for _, row in connections_df.iterrows():
    sta1, sta2, line = int(row['station1']), int(row['station2']), int(row['line'])

    if sta1 in cd and sta2 in cd:
        distance = heuristic_function_haversign(cd[sta1], cd[sta2])
        g.add_edge(sta1, sta2, distance)

class Dijkstra(SPAlgorithm):
    def __init__(self):
        pass

    def calc_sp(self, graph: WeightedGraph, source: int, k: int):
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
                if v in Q and relaxations[u] < k:
                    alt = dist[u] + graph.w(u, v)
                    if alt < dist[v]:
                        dist[v] = alt
                        prev[v] = u
                        relaxations[u] += 1
        return (dist, prev)

class Item: 
    def __init__(self, f_score: int, node: any):
        self.f_score = f_score
        self.node = node 

class MinHeap: 
    def __init__(self, items: list[Item]):
        self.items = items 
        self.length = len(items)
        self.build()

        self.map = {}
        for i in range(self.length): 
            self.map[self.items[i].node] = i 
    
    def left_index(self, index): 
        return 2 * (index + 1) - 1

    def right_index(self, index): 
        return 2 * (index + 1)
    
    def parent_index(self, index): 
        return (index - 1) // 2
    
    def heapify(self, index): 
        min_index = index

        if self.left_index(index) < self.length and self.items[self.left_index(index)].f_score < self.items[index].f_score:
            min_index = self.left_index(index)

        if self.right_index(index) < self.length and self.items[self.right_index(index)].f_score < self.items[min_index].f_score: 
            min_index = self.right_index(index)

        if min_index != index:
            self.items[index], self.items[min_index] = self.items[min_index], self.items[index]

            self.map[self.items[index].node] = index
            self.map[self.items[min_index].node] = min_index

            self.heapify(min_index)
        
    def build(self, ): 
        for i in range(self.length // 2 - 1, -1, -1):
            self.heapify(i)
    
    def insert(self, item: Item): 
        if len(self.items) == self.length: 
            self.items.append(item)
        else: 
            self.items[self.length] = item
        self.map[item.node] = self.length
        self.length += 1
        self.swim_up(self.length - 1)
    
    def swim_up(self, index): 
        while index > 0 and self.items[index].f_score < self.items[self.parent_index(index)].f_score: 
            self.items[index], self.items[self.parent_index(index)] = self.items[self.parent_index(index)], self.items[index]

            self.map[self.items[index].node] = index
            self.map[self.items[self.parent_index(index)].node] = self.parent_index(index)
            index = self.parent_index(index)
    
    def extract_min(self, ): 
        self.items[0], self.items[self.length - 1] = self.items[self.length - 1], self.items[0]

        self.map[self.items[self.length - 1].node] = self.length - 1
        self.map[self.items[0].node] = 0

        min_node = self.items[self.length - 1]
        self.length -= 1
        self.map.pop(min_node.node)
        self.heapify(0)
        return min_node

    def get_nodes(self, ): 
        return [item.node for item in self.items]

    def is_empty(self): 
        return self.length == 0

#a star immplementation modified to cater for destination
class AStar(SPAlgorithm):
    def __init__(self):
        pass

    def calc_sp(self, graph: WeightedGraph, source, destination, heuristic):
        def construct_path(came_from, src, dst):
            current = dst
            path = []
            while current != src:
                path.insert(0, current)
                current = came_from[current]
            path.insert(0, src)
            return path

        open_set = MinHeap([])
        came_from = {}
        g_score = {}
        f_score = {}

        for node in graph.graph.keys():
            came_from[node] = None
            g_score[node] = float('inf')
            f_score[node] = float('inf')

        g_score[source] = 0
        f_score[source] = heuristic(source, destination)
        
        open_set.insert(Item(f_score[source], source))

        while not open_set.is_empty():
            current = open_set.extract_min().node

            if current == destination:
                return came_from, construct_path(came_from, source, destination)

            for neighbor in graph.get_adj_nodes(current):
                tentative_g = g_score[current] + graph.w(current, neighbor)
                if tentative_g < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g
                    f_score[neighbor] = tentative_g + heuristic(neighbor, destination)
                    if neighbor not in open_set.map:
                        open_set.insert(Item(f_score[neighbor], neighbor))

        return 0

def path(prev, destination):
    path = []
    while destination is not None:
        path.insert(0, destination)
        destination = prev[destination]
    return path


def djkistra_vs_a_star(graph: WeightedGraph, heuristic, stations):
    results = []
    dijkstra_times = []
    a_star_times = []

    dijkstra = Dijkstra()
    a_star = AStar()

    for source in stations:
        start = timeit.default_timer()
        dist_dijkstra, prev_dijkstra = dijkstra.calc_sp(graph, source, k=3)
        stop = timeit.default_timer()
        dtime = stop - start
        dijkstra_times.append(dtime)

        for destination in stations:
            if source == destination:
                continue 
            start = timeit.default_timer()
            came_from_a_star, path_a_star = a_star.calc_sp(graph, source, destination, heuristic)
            stop = timeit.default_timer()
            atime = stop - start
            a_star_times.append(atime)

            results.append({
                'source': source, 'destination': destination, 'dijkstra_time': dtime, 'a_star_time': atime, 'dijkstra_path': path(prev_dijkstra, destination),'a_star_path': path_a_star
            })
    
    num_lines_used, lines_used = line_counter(path_a_star, connections_df)
    print(num_lines_used, lines_used)
    print(f"Average Dijkstra time: {sum(dijkstra_times)/len(dijkstra_times):.6f} s")
    print(f"Average A* time: {sum(a_star_times)/len(a_star_times):.6f} s")

    # print scatter plot for dijkstra
    iterations = list(range(len(dijkstra_times)))

    # Calculate average time
    avg_time = np.mean(dijkstra_times)

    # Plot scatter points
    plt.scatter(iterations, dijkstra_times, color='blue', label='Time per iteration')

    # Plot average line
    plt.axhline(y=avg_time, color='red', linestyle='--', label=f'Average Time = {avg_time:.5f}s')

    # Add labels and title
    plt.xlabel('Iterations')
    plt.ylabel('Time (s)')
    plt.title('Iteration vs Time (Dijkstra)')
    plt.legend()
    plt.grid(True)

    # Show plot
    plt.show()

    # print scatter plot for A*
    iterations = list(range(len(a_star_times)))

    # Calculate average time
    avg_time = np.mean(a_star_times)

    # Plot scatter points
    plt.scatter(iterations, a_star_times, color='blue', label='Time per iteration')

    # Plot average line
    plt.axhline(y=avg_time, color='red', linestyle='--', label=f'Average Time = {avg_time:.5f}s')

    # Add labels and title
    plt.xlabel('Iterations')
    plt.ylabel('Time (s)')
    plt.title('Iteration vs Time (A*)')
    plt.legend()
    plt.grid(True)

    # Show plot
    plt.show()

    return results

stations = list(g.graph.keys())
results = djkistra_vs_a_star(g, h, stations)
for result in results[:100]:
    print(f"Source: {result['source']}")
    print(f"Destination: {result['destination']}")
    print(f"Dijkstra's path: {result['dijkstra_path']} (Time: {result['dijkstra_time']:.4f}s)")
    print(f"A star path: {result['a_star_path']} (Time: {result['a_star_time']:.4f}s)\n")