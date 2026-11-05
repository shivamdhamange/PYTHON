''' 

GENERATORS 

#Generator: It is a concise way to create a generator object,which allows you to generate values one at a time,
lazily (om-demand) , rather than storing them all in memory like a list comprehension.

It's similar to a list comprehension but uses parentheses () instead of square brackets[],and it produces a generator instead of a list.

*Syntax :
(expression for item in iterable if condition)

'''


# example expression generators
# expression for item in iterable
result = (j for j in range(1,6))
print(next(result))
print(next(result))
print(next(result))
print(next(result))
print(next(result))


result1 = (i*2 for i in range(1,6))
print(next(result1))
print(next(result1))
print(next(result1))
print(next(result1))
print(next(result1))


result2 = (k**2 for k in range(1,6))
print(next(result2))
print(next(result2))
print(next(result2))
print(next(result2))
print(next(result2))


# using for loop
result2 = (k**2 for k in range(1,6))

for i in result2:
    print(i)



'''# yield keyword : yield is a keyword used in a function to turn into a generator.
Instead of returning a single value
and ending (like return) yield pasuses the function ,
 produces a value to the caller and saves the function's state.'''


#  return will not remenber prvious value but yield will remenber the previous value
# countdown timer

def counter(n):
    while n>0:
        yield n
        n=n-1
gen = counter(5)
print("counter")
print(next(gen))  # output 5  #  return will not remenber prvious value but yield will remenber the previous value
print("next counter")
print(next(gen)) 
print("next counter")
print(next(gen)) 
print("next counter")
print(next(gen)) 
print("next counter")
print(next(gen)) 



'''filter odd numbers
generate odd numbers
'''

# Generate odd numbers from 1 to 10 using yield.
odd=(x for x in range(1,11) if x%2!=0)
for o in odd:
    print(o)

    
# Generate even numbers from 1 to 50 using yield.
even=(x for x in range(1,51) if x%2==0)
for e in even:
    print(e)