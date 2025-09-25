# RANDOM ACCESS FILE OPERATION.

# tell()
# seek(offset,from_where)
f = open ("data.txt","r")
print(f.read(5)) # read first 5 characters
print("pointor at:",f.tell())  # shows position
f.seek(0)  # moves pointer to beginning
print(f.read(5))  # read again from start 
f.close() 




