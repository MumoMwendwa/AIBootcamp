#divide and conquer with comments
def binary_search(arr, target): 
    left, right = 0, len(arr) - 1 # Initialize left and right pointers
    while left <= right:          # Continue until the pointers meet
        mid = left + (right - left) // 2 # Calculate mid index to avoid overflow
        if arr[mid] == target:   # Check if mid element is the target
            return mid           # Target found, return index
        elif arr[mid] < target:  # If target is greater, ignore left half
            left = mid + 1     
        else:                  
            right = mid - 1      # If target is smaller, ignore right half
    return -1                    # Target not found

# Example usage
arr = [1, 2, 3, 4, 5, 6]
target = 4
result = binary_search(arr, target)
print("Element found at index:", result)    # Output: Element found at index: 3
if result != -1:
    print("Element found at index:", result)    # Output: Element found at index: 3 
else:
    print("Element not found in the array")