'''n=5
for i in range(n):
    for j in range(n):
        print("*",end=" ")
    print()'''


#right angle triangle pattern
'''n=5
for i in range(n):
    for j in range(i+1):
        print("*",end=" ")
    print()'''


#inverted right angle triangle pattern
'''n=5
for i in range(n):
    for j in range(n-i):
        print("*",end=" ")
    print()'''



#Printing of pyramid pattern
'''n=5
for i in range(n):#i=0,1,2,3,4
    for j in range(n-i-1):#4,3,2,1,0 spaces
        print(" ",end=" ")
    for k in range(2*i+1):#1,3,5,7,9 stars
            print("*",end=" ")
    print()'''


#Armstrong Number
'''n=int(input("enter the number:"))
sum=0
temp=n #153
while temp>0: #153
    digit=temp%10 #3
    sum+=digit**3 #27
    temp=temp//10 #15
if sum==n:
    print("armstrong number")
else:
    print("not armstrong number")'''


#Hollow square pattern 
'''n=int(input("enter the number:"))
for i in range(n):
    for j in range(n):
        if i==0 or i==n-1 or j==0 or j==n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()'''



#pascals patterns 
n=int(input("enter the number:"))
for i in range(n):
    for j in range(n-1-i):
        print(" ",end=" ")
    for k in range(i+1):
        print(("1 1"),end=" ")
    print()

