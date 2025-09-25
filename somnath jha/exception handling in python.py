#ex:1
# handling zero division error:
try:
 x=10/0
# except zero division error:
print["x cannot divide by zero"]
finally:
print["v program ended"]
 
 
 # ex:3
 # catch any excepyion:
 try:
     f=open("data.txt")
# except exception case:
 print("error:,e")
finally:
print("file handling attempted") 
     
# ex:2 
# multiple exceptions:
try:
num = int("abc")
result=10/0
# except value erroe:
print("x invalid number")
# except zero division error:
print("x cannot ndivide by zero")
finally:
print("v done")
