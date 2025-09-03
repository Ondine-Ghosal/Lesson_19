def arrayMean(arr, arr_size):
    t_sum = 0
    for i in range(0, arr_size):
        t_sum += arr[i]
    return float(t_sum/arr_size)

def arrayMedian(arr, arr_size):
    sorted(arr)
    if arr_size % 2 != 0:
        return float(arr[int(arr_size/2)])
    return float((arr[int((arr_size - 1) / 2)] + arr[int(arr_size / 2)]) / 2.0)

arr = [1, 4, 5, 3, 2, 8, 5, 2, 6, 8]
print("The mean of the array is", arrayMean(arr, len(arr)), "\nThe median of the array is ", arrayMedian(arr, len(arr)))