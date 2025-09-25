# file handing in python :
f= open ("data.txt",'r')  # open in read mode

# writing data to a file:
f = open("data.txt",'w')
f.write("hello,python!\n") 
f.close()

# write lines()
f=open("data.txt",'w')
f.writelines  (["line1\n","line2\n","line3\n"])
f.close()

# reading data from a file:
f = open ("data.txt","r")
print(f.read())  # read entrie file
print(f.read(5))  # read first 5 characters
f.close()

# read line():
f = open ("data.txt","r")
print(f.readline()) # first line
print(f.readline()) # second line
f.close()

# read lines():
f = open ("data.txt","r")
lines = f.readlines()
print(lines)  # ['line1\n','line2\n','line3\n']
f.close()


