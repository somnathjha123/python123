# INDEXING AND SLICING ON ARRAYS:- 
# 1.
import array
arr=array.array("i"[10,20,30,40,50])
print("first element:",array[0])
print("last element:",array[0]) 

#2.
import array
arr = array.array('i'[10,20,30,40,50])
slice_arr=arr[2:5]
print("sliced array",slice_arr) 

#3.
import array
arr = array.array('i'[10,20,30,40,50,60,70])
silce_arr = arr[-5:2]
print("sliced array with negative index:",silce_arr)

#4.
import array
arr =array.array('i'[10,20,30,40,50,60,70])
silce_arr = arr[::2]
print("every second element:",silce_arr)

#5.
import array
arr = array.array('i'[5,10,15,20,25,30])
# silce first 4 element
silce_arr = arr[:4]
# calculate sum using a loop
total = 0
for num in silce_arr:
    total += num
print("silced array:",silce_arr)
print("sum:",total)

#6.
import array
num = array.array('i'[1,2,3,4,5])
reversed_arr = num[::-1]
print("reversed array :", reversed_arr) 

  
                                                                                         