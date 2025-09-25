#colors = ('red', ' green', 'blue')
#colors[0] = 'pink'  #this will raise an error : type error

#TUPLE INDEXING
fruits = ('apple', 'banana', 'mango', 'grapes','orange')
print(fruits[0])
print(fruits[2])
print(fruits[-1])
print(fruits[-2])

#slicing:
#slicing helps extract multiple elements of one using start:stop:step
#example
fruits = ('apple', 'banana', 'mango', 'grapes', 'orange')
#slice from index 1 to 3 (does not include index 3)
print(fruits[1:3])
#slice from beggining upto index 3
print(fruits[:3])

#slice from index 2 to end
print(fruits[2:])

#step slicing:Every second element
print(fruits[::-1])

#COUNT METHOD
#  .count()  ---> count occurances of an element
#Example
numbers = (1, 2, 3, 2, 1, 2)
count_2 = numbers.count(2)
print(count_2) 



#INDEX METHOD
# . index() --->find the index of first occurance of an element
#example
fruits = ('apple', 'banana', 'mango')
index_apple = fruits.index('apple')
print(index_apple)
