def minElement(a, size):
    temp = a[0]
    for i in range(1, size):
        temp = min(temp, a[i])
    return temp

def maxElement(a, size):
    temp = a[0]
    for i in range(1, size):
        temp = max(temp, a[i])
    return temp

a = [12, 1234, 78, 67]
size = len(a)
print("The max element of the array is", maxElement(a, size), "\nThe min element of the array is", minElement(a, size))