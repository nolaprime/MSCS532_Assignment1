def insertion_sort_decreasing(arr):
    """
    Sorts an array in monotonically decreasing order using Insertion Sort.
    """
    # Start from the second element as the first element is already sorted
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        
        # Change the condition to key > arr[j] to sort in decreasing order
        while j >= 0 and key > arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        
        arr[j + 1] = key
    return arr