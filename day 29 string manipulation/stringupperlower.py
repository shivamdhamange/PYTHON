# upper()  convert to upper case
choice = input("enter yes or no").upper()

if choice == "yes":
    print("yes")



# lower()  convert to lower case
choice = input("enter yes or no").lower()

if choice == "yes":
    print("yes")


# strip() removes leading and ending white space
choice = input("enter yes or no").strip()

if choice == "yes":
    print("yes")


# replace(old,new)  replace old with new
company = "itp"

c = company.replace("itp","ITpreneur")

print(c)

# split()  split string into list
st = "shivam ,danish ,athar"
l = st.split(",")
print(type(l))
print(l)
for i in l:
    print(i)


# join(list) join list

custumer = ["11","falguni","falguni@gmail.com"]
c = ":".join(custumer)
print(c)




