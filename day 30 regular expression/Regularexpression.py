'''
Regular expression (basic ppattern matching)
'''
'''
basic pattern matching

re.search -- scans through the target stringlooking for the first location where 
the regular expression produces a match it return a match object if founf otherwise none

'''
import re
text = "the shivam phone no is : 91-7444754659."

pattern = r"\d\d-\d\d\d\d\d\d\d\d\d\d"
result = re.search(pattern,text)
if result:
    print(f"Phone number : {result.group()}")
    # group function display karta hai
else:
    print("not found")



