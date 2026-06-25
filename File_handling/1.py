age = int(input("enter your age : "))
f = open("age.txt", 'w') # w is used to write data 
f.write(str(age)) # str is used to convert integer to string aas txt file can only store string data
f.close()

# f is file handler or file pointer or file object