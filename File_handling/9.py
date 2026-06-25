h = open("Hello.txt", 'r')
data = h.read()
print(data)
h.close()

h = open("Hello.txt", 'rb') # b for binary mode means encoding is not considered while r, w allow encoding
data = h.read()
print(data) # it also prints line specifiers like \r , \n 
h.close()
