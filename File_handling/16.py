files = []
merged_file = ""

while True:
    f_name = input("Enter the file name : ")
    files.append(f_name)
    ans = input("Do you want to add more files ? (y/n) : ")
    if ans.lower() != 'y':
        break

for file in files:
    filename = file+".txt"
    f = open(filename, 'r', encoding='utf-8')
    merged_file += f.read()+"\n"
    f.close()

print(merged_file)    