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

if __name__ == "__main__":
    # Simulated dataset of fuel hauling truck driver hours
    driver_hours = [45.5, 60.0, 32.2, 55.1, 40.0, 68.5, 12.0]
    
    print("Original driver hours:", driver_hours)
    
    # Sort the array
    sorted_hours = insertion_sort_decreasing(driver_hours)
    
    print("Sorted driver hours (Decreasing):", sorted_hours)