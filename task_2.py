def binary_search_fractional(arr, target):
    low = 0
    high = len(arr) - 1
    iterations = 0
    upper_bound = None

    while low <= high:
        iterations += 1
        mid = (low + high) // 2
        
        if arr[mid] == target:
            return (iterations, arr[mid])
        
        if arr[mid] < target:
            low = mid + 1
        else:
            upper_bound = arr[mid]
            high = mid - 1

    return (iterations, upper_bound)


sorted_floats = [1.1, 1.5, 2.4, 3.6, 4.8, 5.9, 7.2]
target_val = 3.0

result = binary_search_fractional(sorted_floats, target_val)
print(f"Масив: {sorted_floats}")
print(f"Шукаємо: {target_val}")
print(f"Результат (ітерації, верхня межа): {result}") 
