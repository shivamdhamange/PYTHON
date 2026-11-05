# membership operator (in or not in)

#example of membership operator in 
course=["java","html","python"]
c=input("enter course to search in list")
result = c in course
if result==True:
    print("course is  available")
else:
    print("course is not available")

# not in
course=["java","html","python"]
c=input("enter course to search in list")
result = c not in course
if result==True:
    print("course is not available")
else:
    print("course is available")



'''
MEMBERSHIP OPERAOR FOR STRINGS
'''

print("py" in "python")
print("ho" in "python")
print("n" in "python")
print("sh" in "python")


fullName = input("enter your full name")
fn = input("eneter string to search")
result = fn in fullName
print(result)

if result:
    print("substring found")
else:
    print("not found")

# membership operator in dictionary
#search key
student = {"name":"shivam","rNo":34}
s = input("enter key to search")
result = s in student
if result:
    print("key is found in dict")
else:
    print("key not found")

#search value
t = input("enter value to search")
res = t in student.values()
if res:
    print("value is found in dict")
else:
    print("value not found")

# membership operator on range

result = 4 in range(1,10)
print(result)


result = 4 in range(1,10,2)
print(result)