'''x=int(input("enter the number:"))
y=int(input("enter the number:"))
try:
    print(x/y)
except ZeroDivisionError as e:
    print(e)
except ValueError as e:
    print(e)
finally:    # if will automatically execute result 
    print("done")'''


'''for i in range(5):
    if i==4:
        break
    print(i)
else:
    print("done")'''
'''try:
    a=int(input("enter the number:"))
    print(a)
except ValueError as e:
    print(e)
else:
    print("done")'''


'''#To throw error 
a=int(input("enter the number:"))
if a<0:
    raise ValueError("number is negative")
else:
    print(a)'''


'''#keep asking valid integer number 
#if not valid integer number,print error 
while True:
    try:
        a=int(input("enter the number:"))
        print("entered number",a)
        break
    except ValueError:
        print("Error:enter the valid number")'''
#HANDLE INDEX ERROR WHILE ACCESSING LIST ELEMENTS IF IT IS OUT OF RANGE
l=[1,2,3,4,5,6,7,8,9,10]
try:
    print(l[10])
except IndexError as e:
    print(e)


    


                





