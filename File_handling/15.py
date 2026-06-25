f1 = open("Hello.txt", 'r')
f2 = open("Copy.txt", 'w')
data = f1.readlines()
for line in data:
    f2.write(line)
f2.close()    
f1.close()    