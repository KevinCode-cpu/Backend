f = open("Hello.txt", 'r')
# we have to find total number of characters , words and line in the txt file
 
no_of_chars = 0 
no_of_words = 0 
no_of_lines = 0 
for line in f:
    no_of_lines += 1 
    line = line.strip("\n") # strip() is used to remove new line character from the line
    no_of_chars += len(line)
    list1 = line.split()
    no_of_words += len(list1)

print("Number of characters are :", no_of_chars)
print("Number of words are :", no_of_words)    
print("Number of lines are :", no_of_lines)
f.close()