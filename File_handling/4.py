f = open("age.txt", mode = 'r', buffering=10, encoding= 'utf-8') # for keyword arguments please specify name e.g. mode = 'r  and here utf-8 for linux and cp1252 for windows
                   # for positional arguments keep this structure : file name, mode, buffering, encoding, errors, newline, closefd, opener

if f:
    print("file opened successfully")
    print(f.read())
f.close()                       