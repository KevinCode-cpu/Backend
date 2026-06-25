f = open("data.txt", 'w') 
f.write("Hello,\nthis is a sample text file.\n")

list1 = ["carry\n", "cherry\n", "banana\n"]
f.writelines(list1) # writelines() is used to write multiple lines at once
f.close() 

# mode = x is also used to write data but if the file is already present then it will give error