#                   File Operation


f_write = open("file.txt" , "wt")
f_write.write("This is a sample text")
f_write.close()

f = open("file.txt" ,"rt")
for line in f:
    print(line)
f.close()



def print_file_content(f):
    if f is not None:
        print("Printing line content :")
        for line in f:
            print(line)
        f.close()

print("*****************")


f_write = open("file.txt" , "at")
f_write.write("\nThis is a sample text to get appended to the new file")
f_write.close()

f = open("file.txt" ,"rt")
print(f.readline())
print(f.readline())
print(f.readline())


print("*****************")

f_create = open("file_new.txt","xt")
f_create.write("Hello World")
f_create.close()

print("File Created ")

f_new_open =open("file_new.txt" , "rt")
print_file_content(f_new_open)

import os
print("IS File Exist : " , os.path.exists("file_new.txt"))
os.remove("file_new.txt")

print("File deleted ")
print("*****************")
#When we use "with" statement when opening a file: Then you do not have to worry about closing your files, the with statement takes care of that.
with open("file.txt" ,"rt") as f:
    for line in f:
        print(line)

