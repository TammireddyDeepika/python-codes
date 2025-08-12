'''conditional statements:these are used to run a block of code in python.'''
'''These are categorized into 3 types.
1.decision making statements
2.looping/iterative statements
3.jumping/transfer statements'''
'''Decision making statements:Decision making statements are used to control the flow of execution based on specific conditions given that is true or false.'''
'''They are categorized into 5 types.
1.if 
2.if-else 
3.elif 
4.nested if
5.shorthand if'''
'''1.if:which is used to execute only true conditions.if is a predefined keyword.
syntax:if condition:
            statements'''
# age=int(input())
# if age>=18:
#     print("person is eligible for vote")
# input:20
# output:person is eligible for vote
'''2.if-else:if the given condition in if block fails then else block is executed.
syntax:if condition:
           statements
       else:
            statements'''
#1.age=int(input())
# if age>=18:
#     print("person is eligible for vote")
# else:
#     print("person is  not eligible for vote")
# input:18
# o/p:person is eligible for vote
# input:16
# o/p:person is  not eligible for vote
# 2.userid=int(input())
# password=input()
# if userid==123456 and password=="abc@123":
#     print("valid user")
# else:
#     print("not valid check them again")
# i/p:123456
#      abc@123
# o/p:valid user 
# i/p:23456
#     abce123
# o/p:not valid check them again
'''3.elif:if within a if'''
'''Accept the number of days from the user and calculate the charge for library according to the following.
 till 5 days:rs 2/day
 six to ten days:rs 3/day
 11 to 15 days:rs 4/day
 after 15 days:rs 5/day'''
# days=int(input("enter a no. of days"))
# if days<=5:
#     print(days*2)
# elif days>=6 and days<=10:
#     print(days*3)
# elif days>=11 and days<=15:
#     print(days*4)
# elif days>15:
#     print(days*5)
# else:
#     print("wrong days selected")
# 1.input:enter a no. of days 3
# output:     6
# 2.input:enter a no. of days 6
# o/p:     18
# 3.input:enter a no. of days 12
# o/p:    48
# 4.input:enter a no. of days 20
# o/p:     100
'''write aprogram to accept 2 numbers and mathematical operators and perform operation accordingly'''
# a=int(input("enter first number"))
# b=int(input("enter second number"))
# c=input("enter operator")
# if c=='+':
#     print(a+b)
# elif c=='-':
#     print(a-b)
# elif c=='*':
#     print(a*b)
# elif c=='/':
#     print(a/b)
# elif c=='%':
#     print(a%b)
# elif c=='//':
#     print(a//b)
# else:
#     print("not defined")

#1.i/p:enter first number 8
#     enter second number 7
#     enter operator +
# o/p:15
# 2.i/p:enter first number 9
#    enter second number 10
#     enter operator +
# o/p:  19
# 3.i/p:enter first number 9
# enter second number 10
# enter operator+
# o/p:19
# 4.enter first number10
# enter second number9
# enter operator-
# 1
#5.enter first number9
# enter second number5
# enter operator*
# 45
# 6.enter first number45
# enter second number9
# enter operator/
# 5.0
# 7.enter first number45
# enter second number9
# enter operator/
# 5.0
# 8.enter first number 45
# enter second number 9
# enter operator%
# 0
# 9.enter first number 45
# enter second number 9
# enter operator//
# 5
# 10.enter first number 9
# enter second number 9
# enter operator = <
# not defined

'''Accept any city from the user and display the monument of that city '''
# city=input()
# if city=="hyderabad":
#     print("charminar")
# elif city=="bangalore":
#      print(" rose gardens")
# elif city=="chennai":
#     print("marina beach")
# else:
#     print("nothing")
    
# i/p:hyderabad
# o/p:charminar
# i/p:bangalore
# o/p:rose gardens
# i/p:chennai
# o/p:marina beach
# i/p:kerala
# o/p:nothing

'''wtite a program to accept percentage from the user and display the following according to the criteria given '''
'''percentage           category
   <40                  failed
   >=40 and <=55         fair
   >=55 and <=65         good
   >=65                 excellent'''
# percentage=int(input())
# if percentage <40:
#     print("fail")
# elif percentage>=40 and percentage <55:
#     print("fair")
# elif percentage>=55 and percentage <65:
#     print("good")
# elif percentage>=65:
#     print("excellent")
# else:
#     print("not defined")

# i/p:35
# o/p:fail 
# i/p:45
# o/p:fair 
# i/p:55
# o/p:good
# i/p:65
# o/p:excellent

'''looping statements'''
# looping statements: