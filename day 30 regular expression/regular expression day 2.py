'''
/w   charcater and numbers
'''

import re
text = "the shivam phone no is : a91-7444754659."


pattern = r"\w\w\w-\d\d\d\d\d\d\d\d\d\d"
result = re.search(pattern,text)
if result:
    print(f"Phone number : {result.group()}")
    # group function display karta hai
else:
    print("not found")



'''
/w+

'''
'''
FOR GMAIL

'''

import re
text = "the shivam email id is : shivam19@gmail.com"


pattern = r"\w+\@\w+\.\w+"
result = re.search(pattern,text)
if result:
    print(f"email id : {result.group()}")
    # group function display karta hai
else:
    print("not found")


#user input

import re

text = input("enter email id")

pattern = r"\w+\@\w+\.\w+"
result = re.search(pattern,text)
if result:
    print(f"your valid email id: {result.group()}")
    # group function display karta hai
else:
    print("not valid email")
