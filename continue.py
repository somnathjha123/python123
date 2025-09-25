# continue loops:
for number in range(1,6):
   if number ==3:
       print("skipping number 3")
   continue
print("number:",number)

   
# SKIP NEGATIVE NUMBER:
i=-10
while True:
    i +=1
    if 1< 0:
     continue
    if i % 3 ==0:
     continue
    print(i)
    if i>20:
        break
    
    
# skip multiples of 3:
for i in range (1,11):
    if i % 3 == 0:
     continue
    print(i)     