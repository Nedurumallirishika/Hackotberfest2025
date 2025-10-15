def merge_sorted_arrays_two_pointers(arr1, arr2):
    """
    Merges two sorted arrays using the two-pointer method.
    Time Complexity: O(n + m)
    Space Complexity: O(n + m)
    """
    # Create an empty list for the merged array
    merged_array = []
    
    # Initialize pointers for each array
    i = 0  # Pointer for arr1
    j = 0  # Pointer for arr2
    
    # Get the lengths of the arrays
    n = len(arr1)
    m = len(arr2)
    
    # Traverse both arrays and append the smaller element
    while i < n and j < m:
        if arr1[i] <= arr2[j]:
            merged_array.append(arr1[i])
            i += 1
        else:
            merged_array.append(arr2[j])
            j += 1
            
    # Append any remaining elements from arr1
    while i < n:
        merged_array.append(arr1[i])
        i += 1
        
    # Append any remaining elements from arr2
    while j < m:
        merged_array.append(arr2[j])
        j += 1
        
    return merged_array

# Example usage
array1 = [1, 3, 5, 7]
array2 = [2, 4, 6, 8]
print(f"Merged array: {merge_sorted_arrays_two_pointers(array1, array2)}")

# Example with different-sized arrays
array3 = [0, 3, 4, 31]
array4 = [4, 6, 30]
print(f"Merged array: {merge_sorted_arrays_two_pointers(array3, array4)}")
