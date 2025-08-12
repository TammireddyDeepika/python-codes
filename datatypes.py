'''Datatypes are the type of data that a variable is holding on'''
# there are 5 datatypes in python
# 1.number 2.sequence 3.boolean 4.set 5.dictionary
# 1.number datatype() has a.Integer denoted by int() and 0 to n to 0 t0 -n
                        # b.Float denoted by float() and 0 to n.n to 0 to -n.n
                        # c.Complex denoted by complex() and a+bj(for imaginary number only j is considered)
# python datatypes are case sensitive (only lowercase(a-z) letters are taken)
'''type:it is used to identify the type of data'''
'''note: All python datatypes are iocated in a class'''
'''1.number datatypes()'''
#1. a=123
# print(type(a))
# output:<class 'int'>
# 2.a="123"
# print(type(a))
# output:<class 'str'>
# a=23.45
# print(type(a))
# output:<class 'float'>
# a=23+34j
# print(type(a))
# output:<class 'complex'>
'''2.sequence datatypes'''
# a.list
# list is a  collection of elements/values/items,enclosed in [].list values are also called as comma seperated values.
# syntax:listname=[val1,val2,....valn]
# list is mutable.(we can add or remove)
#1.mylist=[1,2,'hi']
# print(mylist)
# output:[1, 2, 'hi']
# 2.mylist=[1,2,'hi']
# print(type(mylist))
# output:<class 'list'>
'''tuple is a  collection of elements/values/items,enclosed in ().tuple values are also called as comma seperated values.'''
# syntax:tuplename=(val1,val2,....valn)
# tuple is immutable(cannot be changed,we cannot add or remove)
# 3.mytuple=(1,2,'hello')
# print(mytuple)
# output:(1, 2, 'hello')
# mytuple=(1,2,'hello')
# print(type(mytuple))
# output:<class 'tuple'>
"""string datatypes"""
# string is a collection of characters enclosed in '' or " " or ''' ''' quotes
# 1.a='abc'
# print(a)
# output:abc
#2.a="hi"
# print(a)
# output:hi
#3.a='''hello'''
# print(a)
# ouput:hello
''' note:if format s('s'or "s" is accepted it is a string otherwise it is a python comment)'''
# a="abc""s"
# print(a)
# output:abcs
'''3.boolean datatypes'''
# 1.a="True"
# print(a)
# output:True
# 2.b="False"
# print(b)
# output:False
# 3.a=True
# print(type(a))
# output:<class 'bool'>
# 4.a=3<5
# print(a)
# output:True
'''4.set datatypes'''
# set:set is a  collection of elements/values/items,enclosed in {}.set values are also called as comma seperated values.
# syntax:setname={val1,val2,...valn}
# 1.myset={12,23,23+67j,"cse",True}
# print(myset)
# output:{(23+67j), True, 'cse', 23, 12}
# 2.myset={12,23,23+67j,"cse",True}
# print(type(myset))
# output:<class 'set'>
'''5.dictionary datatype'''
# dictionary:dictionary is a collection of key value pairs,enclosed in {}
# syntax:dictname={key1:value1,key2:value2,...keyn:valuen}
# 1.mydict={1:"cse",2:2345,3:'abc'}
# print(mydict)
# output:{1: 'cse', 2: 2345, 3: 'abc'}
# 2.mydict={1:"cse",2:2345,3:'abc'}
# print(type(mydict))
# output:<class 'dict'>
