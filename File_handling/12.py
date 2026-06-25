# seek() function is used to change the position of the file pointer or cursor in the file

h = open("Hello.txt", 'r')
 
print( h.tell())
print(h.read(3))
h.seek(1) # now cursor at index 1
print(h.tell())
print(h.read())
h.close()
