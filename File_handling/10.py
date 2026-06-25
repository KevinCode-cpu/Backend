f = open("Hello.txt", 'r')
data = f.readlines()
for line in data:
   print(line, end = "") # end = "" is used to avoid double new lines
f.close()   