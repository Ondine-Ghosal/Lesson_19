def print2largest(a, size):
    largest = second_largest = -2147483648
    for i in range(size):
        if a[i] > largest:
            largest = a[i]
        elif a[i] > second_largest and a[i] != largest:
            second_largest = a[i]
        
    print(second_largest)

a = [1, 2, 3, 4, 5, 7, 5, 6]
size = len(a)
print2largest(a, size)