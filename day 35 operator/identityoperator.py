# identity operator(is or is not)
# == 


l1 = [1,2,3]
l2 = [1,2,3]
l3 = l1
print(l1 == l2)
print(l1 is l2)   # is check address
print(l1 is l3)

print(l1 is not l2)  # check addresss
print(l3)


# check address

print(id(l1))
print(id(l2))
print(id(l3))


n1 = 5
n2 = 5
print(n1 is n2)
print(id(n1))
print(id(n2))


n3 = "shivam"
n4 = "shivam"

print(id(n3))
print(id(n4))

print(n3 is n4)