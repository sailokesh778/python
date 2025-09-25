#List-->type
my_list=(1,2,3,4,)
my_tuple = type(my_list)
print(my_tuple)  #output:(1,2,3,4,)
print(list(my_tuple)) #output: <classtype

#type-->list
my_list = list(my_tuple)
print(my_list)

#list --> set(remove duplicates)
my_list=[1,2,2,3,3,4]
#my_set = set(my-list)
print(my_set)
print (type(my_set))

#set --> list
#my-set ={10,20,30}
#my-list= list(my-set)
print(my_list)

#dictionary --> list of keys
#student = {'name':'john','age': 20,'grade':'A'}
#keys-list = list (student. (keys))print "print "";"
print(keys_list)

#dictionary-> list of values
#student = {'name': 'john', 'age': 20, 'gra