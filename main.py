#print("sameer\nsameer")
#print(r"\tcurrent\new\folder")
#\ is escape character
#program to find odd or even
'''def odd_even(num):
    if num%2==0:
        print("even")
    else:
        print("odd")
odd_even(10)'''

'''l=[1,2,3,4,5]
l.pop(2)
print(l)'''


dict={
"name":"sriram",
"gender":"male",
"age":20,
"courses":["python","java"]
}
'''dict["name"]="Sameer"
dict.update({"courses":["machine learning","data science"]})
print(dict)
print(dict["name"])
print(dict.get("name"))
print(dict.keys())
print(dict.values())
print(dict.items())'''


'''def count(*args):
    print(type(args))
count(1,2,3,4,5)
#count(1,2,3,4,5)
def dicts(**kwargs):
    print(type(kwargs))'''
#dicts(name="sameer",age=20,gender="male")
'''def default(gender,age,name="sameer"):
    print(name,age,gender)'''


#OOPS
l=[1,2,3]
s="string"
len(l)
len(s)

#static typig and dynamic typing 
x=10
x="data"

#remove first and last character and print from reverse order
x="sameer"
x=x[1:-1]
x=x[::-1]
print(x)

'''#create a infinite loop
while True:
    print("hi")'''

#find the sum of number
n=int(input("enter number:"))
x=0
for i in range(n+1):
    x+=i
print(x)





