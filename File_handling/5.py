f = open("age.txt", mode = 'r', buffering=10, encoding= 'cp1252')
print("file name is : ",f.name) # file name dot (.) variable of file object or pointer
print("file mode is : ",f.mode)
print("file is closed : ",f.closed)
print("file encoding is : ",f.encoding)
f.close()
print("file is closed : ",f.closed)