'''looping statements'''
# looping statements:the python looping statements are used in order to run a particular condition for 'n' number of times.These are also called as "iterative statements"
# the statements are 
# 1.for 
# 2.while/entry condition loop
# while:the while statement in python is executed when the condition is true.
'''syntax:while conditin:
             statements
          incrementation/exit statement'''
# i=1
# while i<=10:
#     print(i)
#     i+=1
# o/p:1
# 2
# 3
# 4
# 5
# 6
# 7
# 8
# 9
# 10

# while False:
#     print(while)
    
'''o/p:error:because while is executed when the condition is true'''

# while True:
#     print(i)

'''o/p:not executed:because exit condition is not given '''
    
    
    
    
'''Break:the break statement is used to stop the iteration eventhough the condition is true'''
# i=0
# while i<=10:
#     i+=1
#     if i==5:
#       break
#     print(i)


# o/p:1
# 2
# 3
# 4

'''continue:the statement is used to skip a current iteration and runs the next iteration'''
# i=0
# while i<=10:
#     i+=1
#     if i==5:
#        continue
#     print(i)
    
# o/p:1
# 2
# 3
# 4
# 6
# 7
# 8
# 9
# 10
# 11

'''python for loop'''
# for loop:for loop is used to iterate a sequence of items.
# syntax:for i in sequence:
#             statements
# for is a predefined keyword.i is variable,in is operator,sequence is acondition.
# x=['IT','NON IT','BUSINESS']
# for j in x:
#        print(j)
# o/p:IT
# NON IT
# BUSINESS
# for i in sequence is used for strings and for i in range() is used for numbers.
'''Indexing'''
# Indexing tells about element position.
# list=[12,23.45,56+57j,[1,2,3]]
# print(list[2])
# o/p:(56+57j)
# items/valus/elements=4
# Indexing starts with '0' and ends with 'n-1'.
# Indexing is of 2 types.
# 1.forward 
# 2.backward
# 1.forward:starts with '0',positive,left to right.
# 2.backward:starts with '1',negative,right to left
'''fetch the numbers from 1 to 10'''
# for i in range(10):
#    print(i)
# o/p:0
# 1
# 2
# 3
# 4
# 5
# 6
# 7
# 8
# 9  
'''for loop using break and continue'''
'''using break'''
# for i in range(15):
#    if i==7:
#       break
#    print(i)
# o/p:0
# 1
# 2
# 3
# 4
# 5
# 6
'''using continue'''
# for i in range(15):
#    if i==7:
#       continue
#    print(i)
# o/p:0
# 1
# 2
# 3
# 4
# 5
# 6
# 8
# 9
# 10
# 11
# 12
# 13
# 14




   