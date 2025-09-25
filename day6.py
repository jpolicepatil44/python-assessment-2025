#680
#345
#longest length of palindrome

#def qwer():
    #print("hi")
#qwer()

#def say_hello():
    #print("hello")
#say_hello()


#def qwer():
    #return 10
#qwer()


#def qwer():
    #print("hi")
#def asd():
    #print("hello")
#asd()
#qwer()


#def qwer():
    #print("hi")
#def asd():
    #print("hello")
    #qwer()
#qwer()
#print(2)
#asd()
#qwer()


#def qwer(x,y):
    #print("hi",x,y)
#qwer(10,20)

#def qwer(x):
    #print(x,"hi")
    #return 30
#c=qwer(10)+600
#print(c)

#def qwer(x):
    #if(x==6):
        #return
    #print(x)
    #qwer(x+1)
#qwer(1)

#def square(n):
    #return n*n
#n=int(input())
#result=square(n)
#print(result)

#s=lambda n:n*n
#n=int(input())
#res=s(n)
#print(res)

#f=lambda a,b:a+b
#n=int(input())
#m=int(input())
#result=f(n,m)
#print(result)

#using lambda
#def even(n):
    #return n%2==0
#nums=[1,2,3,4,5,6,7,8,9]
#evens=list(filter(even,nums))
#print(evens)

#without using lambda
#nums=[1,2,3,4,5,6,7,8,9]
#evens=list(filter(lambda n:n%2==0,nums))
#print(evens)

#def update(n):
    #return n*2
#nums=[1,2,3,4,5,6,7,8,9]
#evens=list(filter(lambda n:n%2==0,nums))
#doubles=list(map(update,evens))
#print(doubles)

#nums=[1,2,3,4,5,6,7,8,9]
#evens=list(filter(lambda n:n%2==0,nums))
#doubles=list(map(lambda n:n*2,evens))
#print(doubles)

#from functools import reduce
#nums=[1,2,3,4,5,6,7,8,9]
#evens=list(filter(lambda n:n%2==0,nums))
#doubles=list(map(lambda n:n*2,evens))
#num=reduce(lambda a,b:a+b,doubles)
#print(doubles)
#print(num)

#def odd(n):
    #return n%5==0
#nums=[1,2,3,4,5,6,7,8,9]
#odd=list(filter(odd,nums))
#print(odd)

#square=lambda x:x*x
#print(square(62))

#cube=lambda x:x*x*x
#print(cube(3))

#def nums(n):
    #if n==0:
        #return
    #print(n,end=" ")
    #nums(n - 1)
#n=int(input())
#nums(n)

#print n to 1
#print 1 to n
#print 5 4 3 2 1 2 3 4 5 if input is 5
#find factorial of a number
#reverse a integer using recursion
#check given integer is palindrome or not
#check given input is perfect square or not
#check given input is power of two or not

#num=int(input("enter a number:"))
#fact=1
#for i in range(1,num+1):
    #fact=fact*i
#print("factorial of",num,"is",fact)

#def nums(n):
    #if n==0:
        #return
    #print(n,end=" ")
    #nums(n - 1)
    #if n!=1:
        #print(n,end=" ")
#n=int(input())
#nums(n)

#def rev_num(n,rev=0):
    #if n==0:
        #return rev
    #return rev_num(n//10,rev*10+n%10)
#num=int(input())
#print(rev_num(num))

# def is_palindrome(n,rev=0,temp=None):
#     if temp is None:
#         temp=n
#     if n==0:
#         return temp==rev
#     return is_palindrome(n//10,rev*10+n%10,temp)
# num=int(input())
# print(is_palindrome(num))

# i=int(input("enter a number:"))
# n=int(input())
# if i*i==n:
#     print("perfect square")
# else:
#     print("not perfect square")

def p(a,b):
    if b==0:
        return 1
    return a * p(a,b-1)
a,b=map(int,input().split())
print(p(a,b))