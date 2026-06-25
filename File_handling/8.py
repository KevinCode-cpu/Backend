# exception handling - for file closing 
try:
    f = open("age.txt", 'r')
    content = f.read()
    print(content)
finally:
    f.close()    