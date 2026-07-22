with open("filel.txt","w")as file:
    file.write("hello world")
with open("filel.txt","r")as file:
    print(file.read())
with open("filel.txt","a")as file:
    file.write("python programming")