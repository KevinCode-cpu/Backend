h = open("Hello.txt", 'r')
 # tell() gives the current position of the file pointer or cursor in the file
print( h.tell())
h.read(4) # read 4 characters 
print( h.tell()) # cursor positioned after 4th character but printing 4 becoz indexing starts from 0
h.close()