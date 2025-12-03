

import random
import time
import timeit 
import matplotlib.pyplot as plt 
import numpy as np
import sys 

sys.setrecursionlimit(10000)

# Utitilty functions - some are implemented, others you must implement yourself.

# function to plot the bar graph and average runtimes of N trials
# Please note that this function only plots the graph and does not save it
# To save the graphs you must use plot.save(). Refer to matplotlib documentation
def draw_plot(run_arr, mean, name):
    x = np.arange(0, len(run_arr), 1)
    fig = plt.figure(figsize = (10, 5))
    plt.bar(x, run_arr)
    plt.axhline(mean, color = "red", linestyle = "--", label = "Avg")
    plt.xlabel("Iterations")
    plt.ylabel("Run time in ms order of 1e-6")
    plt.title("Run time for retrieval")
    # plt.show()
    plt.savefig(name)
    
# function to generate random list 
# @args : length = number of items 
#       : max_value maximum value
def create_random_list(length, max_value, item = None, item_index = None):
    random_list = [random.randint(0, max_value) for i in range(length)]

    if item != None:
        random_list.insert(item_index, item)

    return random_list

# function to generate reversed list of a given size and with a given maximum value
def create_reverse_list(length, max_value, item = None, item_index = None):
    reversed_list = [max_value - i for i in range(length)]

    if item != None:
        reversed_list.insert(item_index, item)

    return reversed_list

# function to generate near sorted list of a given size and with a given maximum value
def create_near_sorted_list(length, max_value, item = None, item_index = None):
    near_sorted_list = create_random_list(length, max_value)

    # create a near-sorted list by implmenting a controlled quick sort, 
    # that terminates some point before completion
    def partition(L, lo, hi):
            i = lo
            j = hi 
            v = L[lo]  
            
            k = len(L) / 3

            while True:
                if hi - lo < k:
                     break
                while L[i] <= v:
                    i += 1
                    if i == hi:
                        break
                while L[j] > v:
                    j -= 1
                    if j == lo:
                        break
                if i >= j:
                    break
                L[i], L[j] = L[j], L[i]

            L[lo], L[j] = L[j], L[lo]
            return j

    # a list L is 'k-sorted' if for all i < len(L) - k, L[i] < L[i + k]
    # we use quick sort to k-sort a list, creating a nearly sorted list
    def k_sort(L, lo, hi):
        if hi <= lo:
            return
        j = partition(L, lo, hi)
        k_sort(L, lo, j - 1)
        k_sort(L, j + 1, hi)
        
    k_sort(near_sorted_list, 0, len(near_sorted_list) - 1)

    if item != None:
        near_sorted_list.insert(item_index, item)

    return near_sorted_list

# function to generate near sorted list of a given size and with a given maximum value
def reduced_unique_list(length, max_value, item = None, item_index = None):
    reduced_list = create_random_list(length, max_value)

    i = 1

    # traverse the random list; if the current element is in the prefix of the list, delete the element
    while i < 1:
        if reduced_list[i] in reduced_list[0:i]:
            reduced_list = reduced_list[0:i] + reduced_list[i + 1:]
        else:
            i += 1
    
    if item != None and item not in reduced_list:
        reduced_list.insert(item_index, item)

    return reduced_list

# Implementation of sorting algorithms
class BubbleSort:
    def __init__(self, items_to_sort):
        self.items = items_to_sort

        self.sorted_items = self.items[:]

        for i in range(1, len(self.sorted_items) - 1):
            for j in range(len(self.sorted_items) - 1, i - 1, -1):
                if self.sorted_items[j] < self.sorted_items[j - 1]:
                    self.sorted_items[j], self.sorted_items[j - 1] = self.sorted_items[j - 1], self.sorted_items[j]


    def get_sorted(self,):
        return self.sorted_items
    
class InsertionSort:
    def __init__(self, items_to_sort):
        self.items = items_to_sort
        self.sorted_items=[]

        self.sorted_items = self.items[:]

        for i in range(1, len(self.sorted_items)):
            j = i
            while (j > 0 and self.sorted_items[j] < self.sorted_items[j - 1]):
                self.sorted_items[j - 1], self.sorted_items[j] = self.sorted_items[j], self.sorted_items[j - 1]
                j = j - 1

    def get_sorted(self,):
        return self.sorted_items
    
class SelectionSort:
    def __init__(self, items_to_sort):
        self.items = items_to_sort
        self.sorted_items=[]

        self.sorted_items = self.items[:]

        for i in range(0, len(self.items)):
            min_index = i
            for j in range(i + 1, len(self.sorted_items)):
                if self.sorted_items[j] < self.sorted_items[min_index]:
                    min_index = j
            self.sorted_items[i], self.sorted_items[min_index] = self.sorted_items[min_index], self.sorted_items[i]

    def get_sorted(self,):
        return self.sorted_items
    
class MergeSort:
    def __init__(self, items_to_sort):
        self.items = items_to_sort
        self.sorted_items=[]

        def merge(L, lo, mid, hi, aux):
            i = lo
            j = mid + 1

            for k in range(lo, hi + 1):
                aux[k] = L[k]
            
            for k in range(lo, hi + 1):
                if (i > mid):
                    L[k] = aux[j]
                    j += 1
                elif (j > hi):
                    L[k] = aux[i]
                    i += 1
                elif (aux[j] < aux[i]):
                    L[k] = aux[j]
                    j += 1
                else:
                    L[k] = aux[i]
                    i += 1

        def sort(L, lo, hi, aux):
            if hi <= lo:
                return
            mid = lo + (hi - lo)//2
            sort(L, lo, mid, aux)
            sort(L, mid + 1, hi, aux)
            merge(L, lo, mid, hi, aux)
        
        self.sorted_items = self.items[:]

        aux = [0] * len(self.sorted_items)
        sort(self.sorted_items, 0, len(self.sorted_items) - 1, aux)

    def get_sorted(self,):
        return self.sorted_items
    
class QuickSort:
    def __init__(self, items_to_sort):
        self.items = items_to_sort
        self.sorted_items=[]

        def partition(L, lo, hi):
            i = lo
            j = hi 
            v = L[lo]  

            while True:
                while L[i] <= v:
                    i += 1
                    if i == hi:
                        break
                while L[j] > v:
                    j -= 1
                    if j == lo:
                        break
                if i >= j:
                    break
                L[i], L[j] = L[j], L[i]

            L[lo], L[j] = L[j], L[lo]
            return j

        def sort(L, lo, hi):
            if hi <= lo:
                return
            j = partition(L, lo, hi)
            sort(L, lo, j - 1)
            sort(L, j + 1, hi)
        
        self.sorted_items = self.items[:]
        random.shuffle(self.sorted_items)
        sort(self.sorted_items, 0, len(self.sorted_items) - 1)

    def get_sorted(self,):
        return self.sorted_items

# test all algorithm implementations
test_case = [random.randint(1, 10) for i in range(20)]   
print("Test case array input: ", test_case)

# example run 
bubble_sort = BubbleSort(test_case)
print("After sorting by Bubble Sort: ", bubble_sort.get_sorted())

# run all algorithms
def experiment_A():
    N = 80
    size = 10000
    
    bubble_runs = []
    insertion_runs = []
    selection_runs = []
    merge_runs = []
    quick_runs = []

    # for N trials, generate a random list L
    for _ in range(N):
        L = create_random_list(size, size)

        # perform sort, compute sort time, then append to appropriate list 

        # Bubble Sort 
        start = timeit.default_timer()
        BubbleSort(L)
        stop = timeit.default_timer()
        bubble_runs.append(stop - start)

        # Insertion Sort 
        start = timeit.default_timer()
        InsertionSort(L)
        stop = timeit.default_timer()
        insertion_runs.append(stop - start)
        
        # Selection Sort 
        start = timeit.default_timer()
        SelectionSort(L)
        stop = timeit.default_timer()
        selection_runs.append(stop - start)

        # Merge Sort 
        start = timeit.default_timer()
        MergeSort(L)
        stop = timeit.default_timer()
        merge_runs.append(stop - start)

        # Quick Sort 
        start = timeit.default_timer()
        QuickSort(L)
        stop = timeit.default_timer()
        quick_runs.append(stop - start)

    # plot and save graph
    # print average run time (represented by red dotted line on graph)
    draw_plot(bubble_runs, np.mean(bubble_runs), 'bubble_A.png')
    print("Bubble Sort Average (A):", np.mean(bubble_runs))

    draw_plot(insertion_runs, np.mean(insertion_runs), 'insertion_A.png')
    print("Insertion Sort Average (A):", np.mean(insertion_runs))

    draw_plot(selection_runs, np.mean(selection_runs), 'selection_A.png')
    print("Selection Sort Average (A):", np.mean(selection_runs))

    draw_plot(merge_runs, np.mean(merge_runs), 'merge_A.png')
    print("Merge Sort Average (A):", np.mean(merge_runs))

    draw_plot(quick_runs, np.mean(quick_runs), 'quick_A.png')
    print("Quick Sort Average (A):", np.mean(quick_runs))

    return 0

def experiment_B():
    N = 100
    size = 5000
    
    bubble_runs = []
    insertion_runs = []
    selection_runs = []
    merge_runs = []
    quick_runs = []

    # for N trials, generate a near sorted list L 
    for _ in range(N):
        L = create_near_sorted_list(size, size)

        # perform sort, compute sort time, append to appropriate list 
        # Bubble Sort 
        start = timeit.default_timer()
        BubbleSort(L)
        stop = timeit.default_timer()
        bubble_runs.append(stop - start)

        # Insertion Sort 
        start = timeit.default_timer()
        InsertionSort(L)
        stop = timeit.default_timer()
        insertion_runs.append(stop - start)
        
        # Selection Sort 
        start = timeit.default_timer()
        SelectionSort(L)
        stop = timeit.default_timer()
        selection_runs.append(stop - start)

        # Merge Sort 
        start = timeit.default_timer()
        MergeSort(L)
        stop = timeit.default_timer()
        merge_runs.append(stop - start)

        # Quick Sort 
        start = timeit.default_timer()
        QuickSort(L)
        stop = timeit.default_timer()
        quick_runs.append(stop - start)

    # plot and save graph, then print average run time for each sorting algorithm

    draw_plot(bubble_runs, np.mean(bubble_runs), 'bubble_B.png')
    print("Bubble Sort Average (B):", np.mean(bubble_runs))

    draw_plot(insertion_runs, np.mean(insertion_runs), 'insertion_B.png')
    print("Insertion Sort Average (B):", np.mean(insertion_runs))

    draw_plot(selection_runs, np.mean(selection_runs), 'selection_B.png')
    print("Selection Sort Average (B):", np.mean(selection_runs))

    draw_plot(merge_runs, np.mean(merge_runs), 'merge_B.png')
    print("Merge Sort Average (B):", np.mean(merge_runs))

    draw_plot(quick_runs, np.mean(quick_runs), 'quick_B.png')
    print("Quick Sort Average (B):", np.mean(quick_runs))

    return 0

def experiment_C():
    N = 100
    size = 10000
    
    bubble_runs = []
    insertion_runs = []
    selection_runs = []
    merge_runs = []
    quick_runs = []

    # for N trials, generate a reverse sorted list L
    for _ in range(N):
        L = create_reverse_list(size, size)
        
        # perform sort, compute sort time, append to appropriate list 
        
        # Bubble Sort 
        start = timeit.default_timer()
        sort = BubbleSort(L)
        stop = timeit.default_timer()
        bubble_runs.append(stop - start)

        # Insertion Sort 
        start = timeit.default_timer()
        sort = InsertionSort(L)
        stop = timeit.default_timer()
        insertion_runs.append(stop - start)
        
        # Selection Sort 
        start = timeit.default_timer()
        sort = SelectionSort(L)
        stop = timeit.default_timer()
        selection_runs.append(stop - start)

        # Merge Sort 
        start = timeit.default_timer()
        sort = MergeSort(L)
        stop = timeit.default_timer()
        merge_runs.append(stop - start)

        # Quick Sort 
        start = timeit.default_timer()
        sort = QuickSort(L)
        stop = timeit.default_timer()
        quick_runs.append(stop - start)

    # plot and save graph, then print average run time for each sorting algorithm

    draw_plot(bubble_runs, np.mean(bubble_runs), 'bubble_C.png')
    print("Bubble Sort Average (C):", np.mean(bubble_runs))

    draw_plot(insertion_runs, np.mean(insertion_runs), 'insertion_C.png')
    print("Insertion Sort Average (C):", np.mean(insertion_runs))

    draw_plot(selection_runs, np.mean(selection_runs), 'selection_C.png')
    print("Selection Sort Average (C):", np.mean(selection_runs))

    draw_plot(merge_runs, np.mean(merge_runs), 'merge_C.png')
    print("Merge Sort Average (C):", np.mean(merge_runs))

    draw_plot(quick_runs, np.mean(quick_runs), 'quick_C.png')
    print("Quick Sort Average (C):", np.mean(quick_runs))

    return 0

def experiment_D():
    N = 80
    sizes = [500, 5000, 10000, 20000, 50000]

    # average runs stores the running time average for each list size 
    # runs stores the running times for each iteration of outer for-loop (see below)
    bubble_average_runs = []
    bubble_runs = []

    insertion_average_runs = []
    insertion_runs = []

    selection_average_runs = []
    selection_runs = []

    merge_average_runs = []
    merge_runs = []

    quick_average_runs = []
    quick_runs = []

    # for each size, generate a list of that size and then perform sorts for N trials 
    for size in sizes:
        for _ in range(N):
            L = create_random_list(size, size)
            
            # Bubble Sort
            start = timeit.default_timer()
            BubbleSort(L)
            stop = timeit.default_timer()
            bubble_runs.append(stop - start)
            
            # Insertion Sort
            start = timeit.default_timer()
            InsertionSort(L)
            stop = timeit.default_timer()
            insertion_runs.append(stop - start)

            # Selection Sort
            start = timeit.default_timer()
            SelectionSort(L)
            stop = timeit.default_timer()
            selection_runs.append(stop - start)

            # Merge Sort
            start = timeit.default_timer()
            MergeSort(L)
            stop = timeit.default_timer()
            merge_runs.append(stop - start)

            # Quick Sort
            start = timeit.default_timer()
            QuickSort(L)
            stop = timeit.default_timer()
            quick_runs.append(stop - start)

        # after each iteration of the outer-loop, the data for one list size has been collected
        # the average is stored in average_runs and then runs is cleared for the next iteration
        bubble_average_runs.append(np.mean(bubble_runs))
        bubble_runs = []

        insertion_average_runs.append(np.mean(insertion_runs))
        insertion_runs = []

        selection_average_runs.append(np.mean(selection_runs))
        selection_runs = []

        merge_average_runs.append(np.mean(merge_runs))
        merge_runs = []

        quick_average_runs.append(np.mean(quick_runs))
        quick_runs = [] 

    # plot and save graph, print average run times for each size, then print overall average running time 

    draw_plot(bubble_average_runs, np.mean(bubble_average_runs), 'bubble_D.png')
    print("Bubble Sort Average (D):", np.mean(bubble_average_runs))

    print(bubble_average_runs)

    draw_plot(insertion_average_runs, np.mean(insertion_average_runs), 'insertion_D.png')
    print("Insertion Sort Average (D):", np.mean(insertion_average_runs))

    print(insertion_average_runs)


    draw_plot(selection_average_runs, np.mean(selection_average_runs), 'selection_D.png')
    print("Selection Sort Average (D):", np.mean(selection_average_runs))

    print(selection_average_runs)


    draw_plot(merge_average_runs, np.mean(merge_average_runs), 'merge_D.png')
    print("Merge Sort Average (D):", np.mean(merge_average_runs))

    print(merge_average_runs)


    draw_plot(quick_average_runs, np.mean(quick_average_runs), 'quick_D.png')
    print("Quick Sort Average (D):", np.mean(quick_average_runs))
    
    print(quick_average_runs)

    return 0

def experiment_E():
    N = 100
    size = 5000

    bubble_runs = []
    insertion_runs = []
    selection_runs = []
    merge_runs = []
    quick_runs = []

    # for N trials, generate a reduced unique list L 
    for _ in range(N):
        L = reduced_unique_list(size, size)

        # perform sort, compute sort time, append to appropriate list 

        # Bubble Sort 
        start = timeit.default_timer()
        sort = BubbleSort(L)
        stop = timeit.default_timer()
        bubble_runs.append(stop - start)

        # Insertion Sort 
        start = timeit.default_timer()
        sort = InsertionSort(L)
        stop = timeit.default_timer()
        insertion_runs.append(stop - start)
        
        # Selection Sort 
        start = timeit.default_timer()
        sort = SelectionSort(L)
        stop = timeit.default_timer()
        selection_runs.append(stop - start)

        # Merge Sort 
        start = timeit.default_timer()
        sort = MergeSort(L)
        stop = timeit.default_timer()
        merge_runs.append(stop - start)

        # Quick Sort 
        start = timeit.default_timer()
        sort = QuickSort(L)
        stop = timeit.default_timer()
        quick_runs.append(stop - start)        

    # plot and save graph, print average run times 

    draw_plot(bubble_runs, np.mean(bubble_runs), 'bubble_E.png')
    print("Bubble Sort Average (E):", np.mean(bubble_runs))

    draw_plot(insertion_runs, np.mean(insertion_runs), 'insertion_E.png')
    print("Insertion Sort Average (E):", np.mean(insertion_runs))

    draw_plot(selection_runs, np.mean(selection_runs), 'selection_E.png')
    print("Selection Sort Average (E):", np.mean(selection_runs))

    draw_plot(merge_runs, np.mean(merge_runs), 'merge_E.png')
    print("Merge Sort Average (E):", np.mean(merge_runs))

    draw_plot(quick_runs, np.mean(quick_runs), 'quick_E.png')
    print("Quick Sort Average (E):", np.mean(quick_runs))

    return 0

# call each experiment
experiment_A()
experiment_B()  
experiment_C()
experiment_D()
experiment_E()
    
