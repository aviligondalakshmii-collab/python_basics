'''#class and object
class student:
    name=" hema"
    rollno=" 440"
    dep=" eee"
    clas='2nd year '
    def submit(self):
        print("form submitted")
obj=student()
obj.name="lakshmi"
obj.rollno=3301
obj.dep='csm'
obj.clas='btech 3rd  year'
print(obj.name)
print(obj.rollno)
print(obj.dep)
print(obj.clas)
obj.submit()
#lambda function
a=lambda a,b:a*b
n1=int(input('enter a number'))
n2=int(input('enter a number'))
print(a(n1,n2))
#filter function
a=[10,20,44,77,99,55,333,6,56,78,29,30,42,90,10,3,9,21,35]
dop=list(filter(lambda x:(x%2==1),a))
print('odd numbers are:',dop)
#map function
a=[1,2,5,4,6,7,8,9,45,67]
result=map(lambda x:(x*x),a)
print(list(result))
#functions
def show():
    a=100
    b=400
    print(a+b)
show()

def submit(a,b):
    print('the sum of two numbers is:',a+b)
submit(10,30)
submit(1000,5000)
def greater(x,y):
    if(x>=y):
        print('x is geater')
    else:
        print('y is greater')
greater(300,200)
def fact(n):
    f=1
    for i in range(1,n+1):
     f=f*i
    print(f)
fact(7)
for i in range(1,6+1):
    for j in range(1,6+1):
       print("*",end=" ")
    print( )
for i in range(1,6+1):
    for j in range(1,6+1-i):
        print("*",end=" ")
    print('')

for i in range(1,5+1):
    for j in range(1,5+1-i):
        print(" ",end=" ")
    for k in range(1,i+1):
        print('*',end=" ")
    print()
#pyramid
for i in range(1,5+1):
    for j in range(1,5+1-i):
        print(" ",end=" ")
    for k in range(2*i-1):
        print('*',end=" ")
    print()
#number diomand
for i in range(1,5+1):
    for j in range(1,5+1-i):
        print(" ",end=" ")
    for k in range(2*i-1):
        print(i,end=" ")
    print()
for i in range(1,5):
    for j in range (1,i+1):
        print(" ",end=" ")
    for k in range(1,2*(5-i)):
        print(5-i,end=" ")
    print()
#star diamond
for i in range(1,5+1):
    for j in range(1,5+1-i):#spaces kosam so here spaces less auvthai
        print(" ",end=" ")
    for k in range(2*i-1):#pyramid kosam use chestham
        print("*",end=" ")
    print()
for i in range(1,5):
    for j in range (1,i+1):#here spaces increase auvthai
        print(" ",end=" ")
    for k in range(1,2*(5-i)):#reverse pyramid kosam
        print("*",end=" ")
    print()
#hallow  diamond
for i in range(1,5+1):
    for j in range(1,5-i+1):#spaces increase ayyeki +1 use chesthamu
        print(' ',end=' ')
        #stars+ hallow
    for k in range(1,2*i):#formula2*1-1
        if(k==1 or k==2*i-1):#either i value echina 2 conditions lo 1 true avvali 
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
for i in range(1,5):
    for j in range(1,i+1):#spaces increase ayyeki bottom lo 
        print(' ',end=' ')
        #stars+ hallow
    for k in range(1,2*5-i):
        if(k==1 or k==2*(5-i)-1):#formula 2*(n-i)-1
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
a=input('enter a name')
b=int(input('enter a no:'))
print(f"name:{a},rollno:{b}")
print(a)
print(b)'''
#multi threading
from threading import Thread
import time
def f1():
     for i in range(5):
       print("hello welcome")
       time.sleep(5)
def f2():
     for i in range(5):
         print("processsing")
         time.sleep(6)
t1=Thread(target=f1)
t2=Thread(target=f2)
t1.start()
t2.start()
t1.join()
t2.join()
print("both threads are finished")

































 














































 




























