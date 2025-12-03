import random
import math
import time
import timeit 
import matplotlib.pyplot as plt
import numpy as np
import copy

# Utility functions - some are implemented, others you must implement yourself.

# function to plot the bar graph and average runtimes of N trials
# Please note that this function only plots the graph and does not save it
# To save the graphs you must use plot.save(). Refer to matplotlib documentation
def draw_plot(run_arr, mean):
    x = np.arange(0, len(run_arr), 1)
    fig=plt.figure(figsize=(10, 5))
    plt.bar(x, run_arr)
    plt.axhline(mean,color="red",linestyle="--",label="Avg")
    plt.xlabel("Iterations")
    plt.ylabel("Run time in ms order of 1e-6")
    plt.title("Run time for retrieval")
    plt.show()

def draw_plot_2(run_arr1, run_arr2, label1, label2, title):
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


# function to generate random graphs 
# @args : nodes = number of nodes 
#       : edges = number of edges
def create_random_graph(nodes, edges):
    graph = Graph(nodes)

    e = 0 
    while e < edges: 
        # generate random pair of edges
        node1 = random.randint(0, nodes - 1)
        node2 = random.randint(0, nodes - 1)

        # ignore edges that create a self-loop or parallel edge
        if node1 == node2:
            continue
        if graph.are_connected(node1, node2): 
            continue

        # generate random weight
        weight = random.randint(1, 2 * edges)
        graph.add_edge(node1, node2, weight)
        graph.add_edge(node2, node1, weight)

        # increment edge counter iff edge is added
        e += 1
    return graph

# function to generate random list 
# @args : length = number of items 
#       : max_value maximum value
def create_random_list(length, max_value, item = None, item_index = None):
    random_list= [random.randint(1, max_value) for _ in range(length)]
    return random_list

# hybrid sort
def hybrid_sort(arr, n):
    # base case: n <= 0 -> sort item at index '0'
    if n <= 0:
        return 
    # perform hybrid_sort on left sub-array
    hybrid_sort(arr, n - 1)

    # perform binary search to find target location
    to_insert = arr[n]
    insert_at = recursive_binary_search(arr, to_insert, 0, n)
    
    # insert to_insert at insert_at by shifting elements down 
    index = n 
    while index > insert_at:
        arr[index], arr[index - 1] = arr[index - 1], arr[index]
        index -= 1

# recursive binary search implmenetation, taken from class
def recursive_binary_search(arr, to_insert, lo, hi): 
    if lo >= hi:
        return lo
    mid = (hi + lo) // 2
    if arr[mid] == to_insert:
        return mid
    if arr[mid] < to_insert:
        return recursive_binary_search(arr, to_insert, mid + 1, hi)
    return recursive_binary_search(arr, to_insert, lo, mid)

# insertion sort (iterative, from textbook)
def insertion_sort(arr): 
    for i in range(1, len(arr)):
        j = i
        while (j > 0 and arr[j] < arr[j - 1]):
            arr[j - 1], arr[j] = arr[j], arr[j - 1]
            j = j - 1

def create_random_list(length, max_value):
    return [random.randint(1, max_value) for _ in range(length)]

def create_sorted_list(length, max_value): 
    return sorted(create_random_list(length, max_value))

def create_reverse_list(length, max_value):
    L = create_sorted_list(length, max_value)
    L.reverse()
    return L

def experiment_part_2():
    N = 30
    length = 500
    max_value = 5000

    hybrid_runs = []
    insertion_runs = []

    # perform hybrid and insertion sort on random generated list (aveage case)
    for _ in range(10): 
        L1 = create_random_list(length, max_value) 
        L2 = copy.deepcopy(L1)

        start = timeit.default_timer()
        hybrid_sort(L1, length - 1)
        stop = timeit.default_timer()
        hybrid_runs.append(stop - start)

        start = timeit.default_timer()
        insertion_sort(L2)
        stop = timeit.default_timer()
        insertion_runs.append(stop - start)

    # perform hybrid and insertion sort on sorted list (best case)
    for _ in range(10): 
        L1 = create_sorted_list(length, max_value) 
        L2 = copy.deepcopy(L1)

        start = timeit.default_timer()
        hybrid_sort(L1, length - 1)
        stop = timeit.default_timer()
        hybrid_runs.append(stop - start)

        start = timeit.default_timer()
        insertion_sort(L2)
        stop = timeit.default_timer()
        insertion_runs.append(stop - start)

    # perform hybrid and insertion sort on reverse sorted list (worst case)
    for _ in range(10): 
        L1 = create_reverse_list(length, max_value) 
        L2 = copy.deepcopy(L1)

        start = timeit.default_timer()
        hybrid_sort(L1, length - 1)
        stop = timeit.default_timer()
        hybrid_runs.append(stop - start)

        start = timeit.default_timer()
        insertion_sort(L2)
        stop = timeit.default_timer()
        insertion_runs.append(stop - start)

    draw_plot_2(hybrid_runs, insertion_runs, "Hybrid Sort", "Insertion Sort", "Running Time of Hybrid vs Insertion Sort")
    # draw_plot_2(hybrid_runs[0:10], insertion_runs[0:10], "Hybrid Sort", "Insertion Sort", "Running Time of Hybrid vs Insertion Sort (Random)")
    # draw_plot_2(hybrid_runs[10:20], insertion_runs[10:20], "Hybrid Sort", "Insertion Sort", "Running Time of Hybrid vs Insertion Sort (Sorted)")
    # draw_plot_2(hybrid_runs[20:], insertion_runs[20:], "Hybrid Sort", "Insertion Sort", "Running Time of Hybrid vs Insertion Sort (Reversed)")
    return 0

# binary search dynamic
class binary_search():
    def __init__(self):
        self.A = []

    def iterative_binary_search(arr, n): 
        lo = 0
        hi = len(arr) - 1

        while lo < hi:
            mid = (lo + hi) // 2
            if arr[mid] == n: 
                return True
            if arr[mid] < n:
                lo = mid + 1
            else:
                hi = mid
        return arr[lo] == n
    
    # computes target location of n in arr using binary search
    def insert_at(arr, n): 
        lo = 0
        hi = len(arr) - 1

        while lo < hi:
            mid = (lo + hi) // 2
            if arr[mid] == n:
                lo = mid
                break
            if arr[mid] < n:
                lo = mid + 1
            else: 
                hi = mid
        return arr[lo] == n 

    # merges two sorted arrays into one sorted array
    def merge(arr1, arr2): 
        arr = copy.deepcopy(arr1)

        for elem in arr2:
            i = 0
            while i < len(arr) and elem >= arr[i]:
                i += 1
            arr[:] = arr[0:i] + [elem] + arr[i:]
        return arr

    def search(self, n):
        # perform binary search for n in each sub-array in A
        for arr in self.A:
            if arr and binary_search.iterative_binary_search(arr, n):
                return True
        return False
    
    def insert(self, n):
        # create a new sub-array containing n
        to_insert = [n]
        i = 0

        # traverse non-empty sub-arrays in A
        # we merge sub-arrays encoutered in traversal until hitting an empty array
        while i < len(self.A) and self.A[i]:
            to_insert = binary_search.merge(self.A[i], to_insert)
            self.A[i].clear()
            i += 1
        # self.A[i] represents the first encoutered empty sub-array 
        if i < len(self.A):
            self.A[i] = to_insert
        # if i is not in bounds of A, append to_insert as a new sub-array
        else: 
            self.A.append(to_insert)
    
    def delete(self, n):
        # traverse non-empty sub-arrays in A
        for i in range(len(self.A)):
            # if n is found, delete it
            # redistribute elements in self.A[i] to sub-arrays
            if n in self.A[i]:
                self.A[i].remove(n)
                remaining = self.A[i][:]
                self.A[i].clear()

                for item in remaining: 
                    self.insert(item)
    
    def binary_search_dynamic(arr, n):
        bs = binary_search()

        for elem in arr:
            bs.insert(elem)
        
        return bs.search(n)
        
    
def experiment_part_4():
    N = 30
    length = 500
    max_value = 10000

    # SEARCH
    search_bs1 = []
    search_bs2 = []
    search_bs3 = []
    search_dyn = []

    # perform search operation for all binary search types
    for _ in range(N): 
        L = sorted([random.randint(1, max_value) for i in range(length)])
        n = L[random.randint(0, length - 1)]

        dbs = binary_search()
        for elem in L: 
            dbs.insert(elem)
        
        start = timeit.default_timer()
        binary_search_1(L, n, False)
        stop = timeit.default_timer()
        search_bs1.append(stop - start)

        start = timeit.default_timer()
        binary_search_2(L, n, False)
        stop = timeit.default_timer()
        search_bs2.append(stop - start)

        start = timeit.default_timer()
        binary_search_3(L, n, False)
        stop = timeit.default_timer()
        search_bs3.append(stop - start)

        start = timeit.default_timer()
        dbs.search(n)
        stop = timeit.default_timer()
        search_dyn.append(stop - start)
    
    # INSERT 
    insert_bs1 = []
    insert_bs2 = []
    insert_bs3 = []
    insert_dyn = []

    # perform insert operation for all binary search types
    for _ in range(N): 
        L = sorted([random.randint(1, max_value) for i in range(length)])
        n = random.randint(1, max_value)

        dbs = binary_search() 
        for elem in L:
            dbs.insert(elem)

        L1 = copy.deepcopy(L)
        L2 = copy.deepcopy(L)
        L3 = copy.deepcopy(L)

        start = timeit.default_timer()
        binary_search_1(L, n, True)
        stop = timeit.default_timer()
        insert_bs1.append(stop - start)

        start = timeit.default_timer()
        binary_search_2(L, n, True)
        stop = timeit.default_timer()
        insert_bs2.append(stop - start)

        start = timeit.default_timer()
        binary_search_3(L, n, True)
        stop = timeit.default_timer()
        insert_bs3.append(stop - start)

        start = timeit.default_timer()
        dbs.insert(n)
        stop = timeit.default_timer()
        insert_dyn.append(stop - start)

    draw_plot_4(search_dyn,search_bs1, search_bs2, search_bs3, "Dynamic", "BS1", "BS2", "BS3", "Running times of binary searches (Search)")

    draw_plot_4(insert_dyn,insert_bs1, insert_bs2, insert_bs3, "Dynamic", "BS1", "BS2", "BS3", "Running times of binary searches (Insert)")
    return 0


def draw_plot_4(run_arr1, run_arr2, run_arr3, run_arr4, label1, label2, label3, label4, title):
    x = [(i + 1) for i in range(len(run_arr1))]
    ind = np.arange(len(x))
    width = 0.25
    fig = plt.figure(figsize = (20, 8))

    bar1 = plt.bar(ind-width*0.5, run_arr1, width)
    bar2 = plt.bar(ind + 0.5*width, run_arr2, width)
    bar3 = plt.bar(ind+width*1.5, run_arr3, width)
    bar4 = plt.bar(ind+width*2.5, run_arr4, width)

    plt.xlabel("Trial")
    plt.ylabel("Running time (seconds)")
    plt.title(title)
    plt.xticks(ind + width, x)
    plt.legend((bar1,bar2,bar3,bar4),(label1,label2,label3,label4))
    plt.show()

# binary search  implementation 1 against which you must compare the performance of Part 3 
# modified to accomodate insertion 
def binary_search_1(item_list, to_find, insert: bool):
    lower = 0 
    upper = len(item_list) - 1
    index = None 

    while lower < upper:
        mid = (lower + upper) // 2
        if item_list[mid] == to_find:
            index = mid 
            break 
        if item_list[mid] < to_find:
            lower = mid + 1
        else:
            upper = mid
    if index is None: 
        if to_find > item_list[upper]:
            index = upper + 1
        else: 
            index = lower 
    if not insert:
        if index < len(item_list) and item_list[index] == to_find:
            return index 
        return -1 
    item_list[:] = item_list[0:index] + [to_find] + item_list[index:]

# binary search  implementation 2 against which you must compare the performance of Part 3 
# modified to accomodate insertion
def binary_search_2(item_list, to_find, insert: bool): 
    lower = 0
    upper = len(item_list) - 1
    index = None
    
    while lower <= upper:
        mid = (lower + upper) // 2
        if item_list[mid] == to_find:
            index = mid 
            break
        if item_list[mid] < to_find: 
            lower = mid + 1
        else:
            upper = mid - 1
    if index is None:
        index = lower
    if not insert:
        if index < len(item_list) and item_list[index] == to_find:
            return index
        return -1
    item_list[:] = item_list[0:index] + [to_find] + item_list[index:]

# binary search  implementation 3 against which you must compare the performance of Part 3 
# modified to accomodate insertion
def binary_search_3(item_list, to_find, insert: bool): 
    left = 0
    right = len(item_list) - 1
    index = None

    while left != right:
        mid = (left + right) // 2
        if item_list[mid] < to_find:
            left = mid + 1
        elif item_list[mid] > to_find:
            right = mid
        else: 
            index = mid 
            break
    if index is None:
        if to_find > item_list[right]:
            index = right + 1
        else: 
            index = left  
    if not insert:
        if index < len(item_list) and item_list[index] == to_find:
            return index
        return -1
    item_list[:] = item_list[0:index] + [to_find] + item_list[index:]

# below is code template for part 5
class DirectedWeightedGraph:
    def __init__(self):
        self.adj = {}
        self.weights = {}

    def are_connected(self, node1, node2):
        for neighbour in self.adj[node1]:
            if neighbour == node2:
                return True
        return False

    def adjacent_nodes(self, node):
        return self.adj[node]

    def add_node(self, node):
        self.adj[node] = []

    def add_edge(self, node1, node2, weight):
        if node2 not in self.adj[node1]:
            self.adj[node1].append(node2)
        self.weights[(node1, node2)] = weight

    def w(self, node1, node2):
        if self.are_connected(node1, node2):
            return self.weights[(node1, node2)]

    def number_of_nodes(self):
        return len(self.adj)

def init_d(G):
    n = G.number_of_nodes()
    d = [[float("inf") for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            if G.are_connected(i, j):
                d[i][j] = G.w(i, j)
        d[i][i] = 0
    return d

# Assumes G represents its nodes as integers 0, 1,..., (n - 1)
# this is the unknown algorithm you must reverse engineer for part 6
def unknown(G):
    n = G.number_of_nodes()
    d = init_d(G)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if d[i][j] > d[i][k] + d[k][j]: 
                    d[i][j] = d[i][k] + d[k][j]
    return d

# graph implementation taken from lecture notes
class Graph: 
    def __init__(self, nodes):
        self.adj = {}
        self.weight = {}
        for i in range(nodes): 
            self.adj[i] = []
    
    def are_connected(self, node1, node2): 
        for neighbour in self.adj[node1]:
            if neighbour == node2:
                return True
        return False

    def connected_nodes(self, node):
        return self.adj[node]

    def add_node(self, ): 
        self.adj[len(self.adj)] = []
    
    def add_edge(self, node1, node2, weight): 
        if node1 not in self.adj[node2]:
            self.adj[node1].append(node2)
            self.weight[(node1, node2)] = weight

            self.adj[node2].append(node1)
            self.weight[(node2, node1)] = weight
    
    def number_of_nodes(self, ):
        return len(self.adj)
    
    def number_of_edges(self, ): 
        edges = 0 

        for node1 in self.adj: 
            for node2 in self.adj[node1]:
                edges += 1
        
        return edges // 2
    
    def has_edge(self, src, dst): 
        return dst in self.graph[src]
    
    def get_weight(self, ): 
        total = 0
        for node1 in self.adj:
            for node2 in self.adj[node1]:
                total += self.weight[(node1, node2)]
        return total / 2

# Item class stores key-value pair for heap sort (used for storing edge-weight pairs)
class Item: 
    def __init__(self, value, key):
        self.value = value
        self.key = key
    
    def __str__(self):
        return "(" + str(self.key) + ", " + str(self.value) + ")"   

# min heap implementation taken from class
class Heap: 
    def __init__(self, data):
        self.items = data 
        self.length = len(data)
        self.build()

        self.map = {}
        for i in range(self.length): 
            self.map[self.items[i].value] = i 

    def __str__(self):
        height = math.ceil(math.log(self.length + 1, 2))
        whitespace = 2 ** height + height
        s = ""
        for i in range(height):
            for j in range(2 ** i - 1, min(2 ** (i + 1) - 1, self.length)):
                s += " " * whitespace
                s += str(self.items[j]) + " "
            s += "\n"
            whitespace = whitespace // 2
        return s
    
    def left_index(self, index): 
        return 2 * (index + 1) - 1

    def right_index(self, index): 
        return 2 * (index + 1)
    
    def parent_index(self, index): 
        return (index - 1) // 2
    
    def heapify(self, index): 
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
        
    def build(self, ): 
        for i in range(self.length // 2 - 1, -1, -1):
            self.heapify(i)
    
    def insert(self, node): 
        if len(self.items) == self.length: 
            self.items.append(node)
        else: 
            self.items[self.length] = node
        self.map[node.value] = self.length
        self.length += 1
        self.swim_up(self.length - 1)
    
    def insert_nodes(self, node_list):
        for node in node_list:
            self.insert(node)
    
    def swim_up(self, index): 
        while index > 0 and self.items[index].key < self.items[self.parent_index(index)].key: 
            self.items[index], self.items[self.parent_index(index)] = self.items[self.parent_index(index)], self.items[index]

            self.map[self.items[index].value] = index
            self.map[self.items[self.parent_index(index)].value] = self.parent_index(index)
            index = self.parent_index(index)
    
    def get_min(self): 
        if len(self.items) > 0: 
            return self.items[0]
    
    def extract_min(self, ): 
        self.items[0], self.items[self.length - 1] = self.items[self.length - 1], self.items[0]

        self.map[self.items[self.length - 1].value] = self.length - 1
        self.map[self.items[0].value] = 0

        min_node = self.items[self.length - 1]
        self.length -= 1
        self.map.pop(min_node.value)
        self.heapify(0)
        return min_node

    def decrease_key(self, value, new_key): 
        if new_key >= self.items[self.map[value]].key: 
            return 
        index = self.map[value]
        self.items[index].key = new_key 
        self.swim_up(index) 
    
    def get_element_from_value(self, value): 
        return self.items[self.map[value]]

    def is_empty(self): 
        return self.length == 0

# union find implementation adopted from textbook
class UnionFind:
    def __init__(self, N):
        self.id = [i for i in range(N)]
        self.count = N
    
    def connected(self, p, q): 
        return self.find(p) == self.find(q)

    def find(self, n):
        return self.id[n]
    
    def union(self, p, q): 
        pID = self.find(p)
        qID = self.find(q)

        if (pID == qID):
            return
        
        for i in range(len(self.id)):
            if (self.id[i] == pID):
                self.id[i] = qID
        self.count -= 1

# prims implementation taken from class
def prims(G: Graph) -> Graph:
    mst = Graph(G.number_of_nodes())

    visited = {}
    parent = {}
    for i in range(G.number_of_nodes()):
        visited[i] = False
    
    Q = Heap([])
    Q.insert(Item(0, 0))

    for i in range(1, G.number_of_nodes()):
        Q.insert(Item(i, 99999))
    
    while not Q.is_empty(): 
        min_node = Q.extract_min().value
        visited[min_node] = True

        if min_node != 0: 
            mst.add_edge(min_node, parent[min_node], G.weight[(min_node, parent[min_node])])
        
        for end_node in G.adj[min_node]:
            if not visited[end_node]:
                if G.weight[(min_node, end_node)] < Q.get_element_from_value(end_node).key:
                    Q.decrease_key(end_node, G.weight[(min_node, end_node)])
                    parent[end_node] = min_node
    return mst 

# kruskal's implementation taken from textbook (using UnionFind)
def krushkals(G: Graph) -> Graph:
    mst = Graph(G.number_of_nodes())
    Q = Heap([])
    uf = UnionFind(G.number_of_nodes())

    for node1 in G.adj: 
        for node2 in G.adj[node1]:
            if node1 < node2:
                Q.insert(Item((node1, node2), G.weight[(node1, node2)]))
    
    while (not Q.is_empty() and mst.number_of_edges() < G.number_of_nodes() - 1):
        e = Q.extract_min()
        v = e.value[0]
        w = e.value[1]

        if (uf.connected(v, w)):
            continue
        uf.union(v, w)
        mst.add_edge(v, w, G.weight[(v, w)])
    
    return mst 

def experiment_part_6():
    nodes = 7
    edges = 20
    N = 50

    prims_runs = []
    kruskals_runs = []

    # perform prim's and kruskal's on same set of randomized graphs
    for i in range(N): 
        print(i)
        G = create_random_graph(nodes, edges)

        MST = None 

        start = timeit.default_timer()
        MST = prims(G)
        stop = timeit.default_timer()
        prims_runs.append(stop - start)

        start = timeit.default_timer()
        MST = krushkals(G)
        stop = timeit.default_timer()
        kruskals_runs.append(stop - start)

    draw_plot_2(kruskals_runs, prims_runs, "Kruskal", "Prim", "Running Time of Kruskal's vs Prim's")

