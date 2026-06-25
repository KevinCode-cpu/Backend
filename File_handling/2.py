f = open("Hello.txt", 'r') # r for read
print(f.read())

#print(f.read(10)) # reads first 10 characters and \n or \r also considered as one character
f.close()  

# if 'r , 'w' etc. mode is not written then by default it is read mode

# readline() is used to read one line of the file
# readlines() is used to read all lines of the file
