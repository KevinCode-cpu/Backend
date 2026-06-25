import os
path = input("Enter the directory path where files are stored: ")
path = path.replace("\\", "/") # becoz normally \ is used in windows but in python it is an escape character
print(path)

print(os.list1(path))

def func():
    i=1
    for filename in os.list1(path):
        new_name = path+"car"+str(i)+'.jpg'
        old_name = path+filename
        os.rename(old_name, new_name)
        i+=1

func()           