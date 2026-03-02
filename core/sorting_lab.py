import time
import random

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[0]
    left = [x for x in arr[1:] if x <= pivot]
    right = [x for x in arr[1:] if x > pivot]
    return quick_sort(left) + [pivot] + quick_sort(right)

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr)//2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    while left and right:
        if left[0] <= right[0]:
            result.append(left.pop(0))
        else:
            result.append(right.pop(0))
    return result + left + right

def compare_sorts(n=1000):
    arr = [random.randint(1,1000) for _ in range(n)]
    
    start = time.time()
    quick_sort(arr.copy())
    quick_time = time.time() - start

    start = time.time()
    merge_sort(arr.copy())
    merge_time = time.time() - start

    return quick_time, merge_time