f = open("data.txt","r")

#Writing Data to a File
f = open("data.txt","w")
f.write("Hello,python! \n")
f.close()


f = open("data.txt","w")
f.writelines(["Line1\n","Line2\n","Line3\n"])
f.close()


#Reading Data from a file
f = open("data.txt","r")
print(f.read())
print(f.read(5))
f.close()


f = open("data.txt","r")
print(f.readline())
print(f.readline())
f.close()


f = open("data.txt","r")
lines = f.readlines()
print(lines)
f.close()


#Random access file operations
f = open("data.txt","r")
print(f.read(5))
print("Pointer at:",f.tell())
f.seek(0)
print(f.read(5))
f.close()