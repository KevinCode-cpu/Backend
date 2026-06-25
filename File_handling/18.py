# mode = r+ is used to read and write both
file = open("age.txt", 'r+', encoding='utf-8')
data = file.read()
print(data)
file.write("\nI am 20 years old")
file.close()

# similarly we have w+ mode to write and read both