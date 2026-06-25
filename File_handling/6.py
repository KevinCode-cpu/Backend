f = open("age.txt", 'r') 
print(f.readable()) # true becoz mode = 'r'
print(f.writable()) # false becoz mode = 'r'
f.close()  

if not f.writable():
    print("file is not writable")