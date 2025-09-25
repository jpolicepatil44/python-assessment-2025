#n=int(input("enter a number:"))
#sum=0
#while n:
    #d=n%10
    #sum=sum+d
    #n=n//10
#flag=0
#for i in range(2,sum):
    #if sum%i==0:
        #flag+=1
#if flag==0:
    #print("googly")
#else:
    #print("not googly")

#num=int(input("enter a number:"))
#temp1=num
#temp2=num
#c=0
#while temp1>0:
    #c+=1
    #temp1=temp1//10
#arm=0
#while temp2>0:
    #d=temp2%10
    #arm=arm+d**c
    #temp2=temp2//10
#if arm==num:
    #print("armstrong")
#else:
    #print("not armstrong")

#num=int(input("enter a number:"))
#sqr=num*num
#sum=0
#while sqr>0:
    #d=sqr%10
    #sum=sum+d
    #sqr=sqr//10
#if sum==num:
    #print("neon")
#else:
    #print("not neon")

#num=int(input("enter a number:"))
#while num>9:
    #sum=0
    #while num>0:
        #d=num%10
        #sum+=d
        #num//=10
    #num=sum
#if num==1:
    #print("magic number")
#else:
    #print("not magic")

#num=int(input("enter num:"))
#if num<=1:
    #print("not composite num:")
#c=0
#for i in range(1,num+1):
    #if num%i==0:
        #print(i,end=" ")
        #c+=1
#if c>2:
    #print("composite")
#else:
    #print("not composite")

#num=int(input("enter a number:"))
#sum=0
#for i in range(1,num):
    #if num%i==0:
        #sum=sum+i
#if num==sum:
    #print("perfect num")
#else:
    #print("not perfect num")

#num=int(input("enter a number:"))
#sum=0
#while num>0:
    #d=num%10
    #sum+=d
    #num//=10
#if num%sum==0:
    #print("niven num")
#else:
    #print("not niven")

#num=int(input("enter a number:"))
#org_num=num
#fact=1
#sum=0
#while num>0:
    #d=num%10
    #for i in range(1,d+1):
        #fact=fact*i
    #sum=sum+fact
    #num=num//10
    #fact=1
#if org_num==sum:
    #print("strong num")
#else:
    #print("not strong")

#num=int(input("enter a number:"))
#sum=0
#mul=1
#while num>0:
    #d=num%10
    #sum+=d
    #mul*=d
    #num=num//10
#if sum==mul:
    #print("spy number")
#else:
    #print("not spy")

#l1=list(map(int,input("enter list elements:").split()))
#l2=list(map(int,input("enter list elements:").split()))
#l3=l1+l2
#l3.sort()
#print(l3)

#l1=list(map(int,input("enter list elements:").split()))
#l1[0],l1[-1]=l1[-1],l1[0]
#print(l1)

#l=list(map(int,input("enter list elements:").split()))
#l1=[]
#for i in l:
    #if i not in l1:
    #l1.append(i)
#print(l1)

#l=[1,3,5,2,4,3,1,5,2]
#l1=[]
#for i in l:
    #if l.count(i)%2!=0 and i not in l1:
        #l1.append(i)
        #print(l1)

#l=[12,5,10,7,9,6,5,4,3,1]
#even=[]
#odd=[]
#for i in l:
    #if i%2==0:
        #even.append(i)
    #else:
        #odd.append(i)
#even.sort(reverse=True)
#odd.sort()
#res=even+odd
#print(res)

#l=[3,5,1,2,8,6,4,7]
#l.sort()
#l1=[]
#for i in l:
    #if i%2==0:
        #l1.insert(0,i)
    #else:
        #l1.append(i)
#print(l1)




        




