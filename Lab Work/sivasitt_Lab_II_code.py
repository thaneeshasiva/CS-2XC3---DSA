import random
import copy
import time
import timeit 
import matplotlib.pyplot as plt
import numpy as np

# Utility functions - some are implemented, others you must implement yourself.

# function to plot the bar graph and average runtimes of N trials
# Please note that this function only plots the graph and does not save it
# To save the graphs you must use plot.save(). Refer to matplotlib documentation
def draw_plot(run_arr, title):
    labels = [5, 10, 15, 20] # change labels according to graph
    x = np.array(labels)
    fig=plt.figure(figsize=(10,5))
    plt.xlabel("Number of Edges")
    plt.ylabel("Percentage of Graphs with Cycle")
    plt.xticks([0,1,2,3], labels)
    plt.title(title)
    # plt.axhline(np.mean(run_arr), color = "red", linestyle = "--", label = "Avg")
    points = np.array(run_arr)
    plt.plot(points)
    plt.savefig(title)



# function to generate random graphs 
# @args : nodes = number of nodes 
#       : edges = number of edges
def create_random_graph(nodes, edges):
    graph_edges = []
    i = 0

    while i < edges:
        # generate a random pair of edges
        node1 = random.randint(1, nodes)
        node2 = random.randint(1, nodes)

        # do not include self-loops or parallel edges in graph
        if node1 == node2:
            continue
        if [node1, node2] in graph_edges or [node2, node1] in graph_edges:
            continue
        # append new edge to graph_edges
        graph_edges.append([node1, node2])
        i += 1

    # create GraphI using graph_edges
    # note that this graph only contains nodes connected to one or more edges
    graph = GraphI(graph_edges)

    # add lone nodes to graph
    for i in range(1, nodes + 1):
        if i not in graph.get_graph():
            graph.get_graph()[i] = []

    return graph

# please select one representation from either Graph I or Graph II 
# for this assignment,
# please remove the representation you are not using

# graph implementation using hash map 
class GraphI:
    # using hash map
    def __init__(self, edges):
        self.graph = {}
        for x, y in edges:
            if x not in self.graph.keys():
                self.graph[x] = []
            if y not in self.graph.keys():
                self.graph[y] = []
            self.graph[x].append(y)
            self.graph[y].append(x)

    def has_edge(self, src, dst):
        return dst in self.graph[src] or dst in self.graph[src]

    def get_graph_size(self,):
        return len(self.graph)
    
    def get_graph(self,):
        return self.graph
    
    def has_cycle(self,):
        seen = set()
        graph = self.get_graph()

        # perform DFS_4 on all nodes 
        for node in graph.keys():
            if node not in seen:
                if DFS_4(self, seen, node):
                    return True
        return False
    
    def is_connected(self,node1,node2):
        # use DFS_2 to find a path between node1 and node2
        # if path is an empty list, nodes are not connected
        path = DFS_2(self, node1, node2)
        return len(path) > 0
    
def BFS_2(graph: GraphI, src, dst):
    g = graph.get_graph()
    seen = set()
    path = []

    node = src
    stack = [node]

    parent = {}
    parent[node] = node
    seen.add(node)

    while len(stack) > 0:
        # remove node from front of stack and record its parent
        came_from = node
        node = stack[0]
        stack = stack[1:]
        parent[node] = came_from 

        if node in g.keys():
            # traverse adjacency list of node
            for neighbour in g[node]:
                if neighbour == dst:
                    parent[neighbour] = node
                    path.insert(0, neighbour)
                    
                    # build path by starting from dst and appending parent
                    while neighbour != src:
                        neighbour = parent[neighbour]
                        path.insert(0, neighbour)
                    return path
                if neighbour not in seen: 
                    stack.append(neighbour)
                    seen.add(neighbour)
    return path

def DFS_2(graph: GraphI, src, dst):
    g = graph.get_graph()
    seen = set()
    path = []

    node = src 
    stack = [node]

    parent = {}
    parent[node] = node

    while len(stack) != 0:
        # pop new node from stack and record its parent
        came_from = node
        node = stack.pop()
        parent[node] = came_from 

        if node not in seen:
            seen.add(node)

            # traverse adjacency list of node
            for neighbour in g[node]:
                if neighbour == dst:
                    parent[neighbour] = node
                    path.insert(0, neighbour)
                    
                    # build path by starting from dst and appending parent
                    while neighbour != src:
                        neighbour = parent[neighbour]
                        path.insert(0, neighbour)
                    return path
                stack.append(neighbour)

    # if there is no path, return empty list 
    return path 

def BFS_3(graph: GraphI, src):
    g = graph.get_graph()
    seen = set()

    node = src
    stack = [node]

    predecessor = {}
    seen.add(node)

    while len(stack) > 0:
        node = stack[0]
        stack = stack[1:]

        # traverse adjacency list of node
        for neighbour in g[node]:
            # mark the predecessor of neighbour
            if neighbour not in seen:
                stack.append(neighbour)
                seen.add(neighbour)
                predecessor[neighbour] = node
        
    return predecessor 

def DFS_3(graph: GraphI, src):
    g = graph.get_graph()
    seen = set()

    node = src
    stack = [node]

    predecessor = {}

    while len(stack) != 0: 
        node = stack.pop()
        
        if node not in seen:
            seen.add(node)
            # traverse adjacency list of node
            # mark the predecessor of neighbour as node
            for neighbour in g[node]:
                predecessor[neighbour] = node
                stack.append(neighbour)
                
    return predecessor 

def DFS_4(graph: GraphI, seen: set, node, parent = None):
    g = graph.get_graph(); 
    seen.add(node)

    # traverse adjacency list of neighbour
    for neighbour in g[node]:
        # if neighbour has not been seen, perform DFS_4 recursively
        if neighbour not in seen:
            if DFS_4(graph, seen, neighbour, node):
                return True
        # if neighbour has been seen but it is not parent, there is a cycle
        elif parent != None and parent != neighbour:
            return True
    return False 

# Utility functions to determine minimum vertex covers
def add_to_each(sets, element):
    copy = sets.copy()
    for set in copy:
        set.append(element)
    return copy

def power_set(set):
    if set == []:
        return [[]]
    return power_set(set[1:]) + add_to_each(power_set(set[1:]), set[0])

def is_vertex_cover(G: GraphI, C):
    graph = G.get_graph()

    for start in graph.keys():
        for end in graph[start]:
            if not(start in C or end in C):
                return False
    return True

def MVC(G: GraphI):
    nodes = [i for i in range(G.get_graph_size())]
    subsets = power_set(nodes)
    min_cover = nodes
    for subset in subsets:
        if is_vertex_cover(G, subset):
            if len(subset) < len(min_cover):
                min_cover = subset
    return min_cover

def mvc_1(G: GraphI):
    graph = copy.deepcopy(G.get_graph())
    seen = set()
    C = []

    while len(seen) < len(G.get_graph().keys()):
        v = None
        # find the node with the highest degree that has not been seen    
        for node in graph.keys():
            if node not in seen:
                if v == None:
                    v = node
                elif len(graph[node]) > len(graph[v]):
                    v = node
        seen.add(v)

        # append v and remove it from the graph
        C.append(v)
        graph.pop(v)

        for node in graph.keys():
            if v in graph[node]:
                graph[node].remove(v)
        
        # return C if it is a valid vertex cover, otherwise continue
        if is_vertex_cover(G, C):
            return C
    return C


def mvc_2(G: GraphI):
    graph = copy.deepcopy(G.get_graph())
    C = []

    # keep list of all nodes in graph
    nodes = []
    for node in graph.keys():
        nodes.append(node)

    # randomly pop a node, add to to C, then remove all incident edges 
    while len(nodes) > 0:
        v = nodes.pop(random.randint(0, len(nodes) - 1))
        C.append(v)
        graph.pop(v)

        for node in graph.keys():
            if v in graph[node]:
                graph[node].remove(v)
        
        # return C if it is a valid vertex cover, otherwise continue
        if is_vertex_cover(G, C):
            return C
    return C


def mvc_3(G: GraphI):
    graph = copy.deepcopy(G.get_graph())
    C = []

    # keep list of all nodes in graph
    nodes = []
    for node in graph.keys():
        nodes.append(node)

    # randomly pop two nodes, remove their edge
    while len(nodes) > 0:
        u = random.choice(nodes)
        if len(graph[u]) == 0:
            nodes.remove(u)
            continue
        v = random.choice(graph[u])

        C.append(u)
        C.append(v)

        graph.pop(u)
        graph.pop(v)

        if u in nodes:
            nodes.remove(u)
        if v in nodes:
            nodes.remove(v)
        
        for node in graph.keys():
            if u in graph[node]:
                graph[node].remove(u)
            if v in graph[node]:
                graph[node].remove(v)
        
        # return C if it is a valid vertex cover, otherwise continue
        if is_vertex_cover(G, C):
            return C
    return C


def experiment_1():
    edges = [5, 10, 15, 20]
    nodes = 25
    N = 100
    cycles_prob = [0] * len(edges)

    # for each set of edges, generate N random graphs and compute the proportion that contained cycles
    for i in range(len(edges)): 
        for _ in range(N):
            graph = create_random_graph(nodes, edges[i])
            if graph.has_cycle():
                cycles_prob[i] += 1
        cycles_prob[i] /= 100

    # print(cycles_prob)
    
    draw_plot(cycles_prob, "Probability of Graph Containing Cycles")

def experiment_2():
    nodes = 6
    edges = [1, 5, 10, 15]
    N = 100

    # MVC sizes arrays will store the sum of the sizes of all computed MVCS
    # each index will store the result for a different number of edges
    mvc_sizes = [0] * 4
    mvc_1_sizes = [0] * 4
    mvc_2_sizes = [0] * 4
    mvc_3_sizes = [0] * 4

    # nodes arrays will store the expected values per funtion
    edges_1 = [0] * 3
    edges_5 = [0] * 3
    edges_10 = [0] * 3
    edges_15 = [0] * 3

    # for each number of nodes, generate ~25 random graphs and compute their MVCs
    # in total, there are 100 trials (25 * 4)
    for i in range(len(edges)):
        for _ in range(N // len(edges)):
            G = create_random_graph(nodes, edges[i])

            mvc_sizes[i] += len(MVC(G))
            mvc_1_sizes[i] += len(mvc_1(G))
            mvc_2_sizes[i] += len(mvc_2(G))
            mvc_3_sizes[i] += len(mvc_3(G))

        mvc_1_sizes[i] /= mvc_sizes[i]
        mvc_2_sizes[i] /= mvc_sizes[i]
        mvc_3_sizes[i] /= mvc_sizes[i]

    edges_1 = [mvc_1_sizes[0], mvc_2_sizes[0], mvc_3_sizes[0]]
    edges_5 = [mvc_1_sizes[1], mvc_2_sizes[1], mvc_3_sizes[1]]
    edges_10 = [mvc_1_sizes[2], mvc_2_sizes[2], mvc_3_sizes[2]]
    edges_15 = [mvc_1_sizes[3], mvc_2_sizes[3], mvc_3_sizes[3]]

    title = "Expected Value of MVC Functions, "

    print(edges_1)
    print(edges_5)
    print(edges_10)
    print(edges_15)

    draw_plot(edges_1, title + "1 Edge")
    draw_plot(edges_5, title + "5 Edges")
    draw_plot(edges_10, title + "10 Edges")
    draw_plot(edges_15, title + "15 Edges")

def experiment_3():
    nodes = [5, 10, 15, 20]
    edges = 10
    N = 100

    # MVC sizes arrays will store the sum of the sizes of all computed MVCS
    # each index will store the result for a different number of nodes
    mvc_sizes = [0] * len(nodes)
    mvc_1_sizes = [0] * len(nodes)
    mvc_2_sizes = [0] * len(nodes)
    mvc_3_sizes = [0] * len(nodes)

    # nodes arrays will store the expected values per funtion
    nodes_5 = [0] * 3
    nodes_10 = [0] * 3
    nodes_15 = [0] * 3
    nodes_20 = [0] * 3

    # for each number of nodes, generate ~25 random graphs and compute their MVCs
    # in total, there are 100 trials (25 * 4)
    for i in range(len(nodes)):
        for _ in range(N // len(nodes)):
            G = create_random_graph(nodes[i], edges)

            mvc_sizes[i] += len(MVC(G))
            mvc_1_sizes[i] += len(mvc_1(G))
            mvc_2_sizes[i] += len(mvc_2(G))
            mvc_3_sizes[i] += len(mvc_3(G))
            
        mvc_1_sizes[i] /= mvc_sizes[i]
        mvc_2_sizes[i] /= mvc_sizes[i]
        mvc_3_sizes[i] /= mvc_sizes[i]

    nodes_5 = [mvc_1_sizes[0], mvc_2_sizes[0], mvc_3_sizes[0]]
    nodes_10 = [mvc_1_sizes[1], mvc_2_sizes[1], mvc_3_sizes[1]]
    nodes_15 = [mvc_1_sizes[2], mvc_2_sizes[2], mvc_3_sizes[2]]
    nodes_20 = [mvc_1_sizes[3], mvc_2_sizes[3], mvc_3_sizes[3]]

    # print(mvc_1_sizes)
    # print(mvc_2_sizes)
    # print(mvc_3_sizes)

    title = "Expected Value of MVC Functions, "

    draw_plot(nodes_5, title + "5 Nodes")
    draw_plot(nodes_10, title + "10 Nodes")
    draw_plot(nodes_15, title + "15 Nodes")
    draw_plot(nodes_20, title + "15 Edges")


# Please feel free to include other experiments that support your answers. 
# Or any other experiments missing 

experiment_1()
experiment_2()
experiment_3()