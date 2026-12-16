'''
Sorting algorithm

'''

# BUBBLE SORT

arr = [34,78,23,65,25]
length = len(arr)

for i in range(length):
    for j in range(0,length-1):
        if arr[j]>arr[j+1]:
            temp = arr[j]
            arr[j]=arr[j+1]
            arr[j+1]=temp
print("Sorted array using bubble sort.")
print(arr)


# SELCTION SORT

arr=[25,12,9,10,19]
n = len(arr)
for i in range(n):
 # Assume current index has minimum value
        min_index = i
        # Find actual minimum element
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        #swap the element
        arr[i], arr[min_index] = arr[min_index], arr[i]
print("sorted list")
print(arr)