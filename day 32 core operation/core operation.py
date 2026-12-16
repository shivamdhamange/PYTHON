'''
Core operation

'''

# Traversing 
# insertion 
# deletion


'''
Searching :

Linear Search and Binary Search

'''


# 1 Linear Search : check every item from list works on unsorted data


# Example 1
arr = [2,5,6,1,3,9]
target = 1
for i in range(len(arr)):
        if arr[i] == target:
            print(f"Target present in the list at index {i}")
        elif i == len(arr)-1:
            print(f"Target not present in the list")

# # Example 2
def linearSearch(arr,target):
    for i in range(len(arr)):
        if arr[i] == target:
            return f"Target present in the list at index {i}"
        elif i == len(arr)-1:
            return f"Target not present in the list"
list = [2,5,6,1,3,9]
target = 1
print(linearSearch(list,target))



# 2 Binary Search : compare with middle data must be sorted
#           divide and conquer rule
# for binary search we have to sort elements first


n = int(input("enter size of list"))
list1=[]
for i in range(n):
    k = int(input(f"enter number {i+1}"))
    list1.append(k)
list1.sort()
print(list1)

target = int(input("Enter the target you have to search : "))


low = 0
high = len(list1)-1

while low<high:
    mid = (low+high) // 2
    if list1[mid]==target:
        print(f"element found at index {mid}")
        break
    elif list1[mid]<target:
        low = mid + 1
    else:
        high = mid - 1


