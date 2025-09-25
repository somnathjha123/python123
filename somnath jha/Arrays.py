# ARRAYS:
#  create integer array:
import array
numbers = array.array('i',[1,2,3,4,5])
print(numbers)

# create float array:
import array
floats = array.array('f',[1.1,2.2,3.3]) 
print(floats)

# operations on arrays:
# accessing elements:
import array
nums = array.array('i',[10,20,30,40])
print(nums[0])
print(nums[2])
print(nums[4])

# slicing arrays:
import array
nums = array.array('i',[10,20,30,40,50])
print(nums[1:4])
print(nums[::-1])

# adding elements:
import array
nums = array.array('i',[1,2,3])
nums.append(4)
print(nums) 
 
# insert at specific index:
import array
nums = array.array('i',[1,2,3,4,5]) 
nums.insert(1,10)
print(nums)

# removing elements:
import array
nums = array.array('i'[1,2,3,4])
nums.remove(10)
print(nums) 

# remove element by index:
import array
nums = array.array('i'[2,3,4])
del nums[0]
print(nums)

# ----> basic operations on arrays:
print(len(numbers))
print(sum(numbers))
print(max(numbers))
print(min(numbers))

# arrays vs list :
# ---------------------------------------------
# list:
# 1:>collect items of miliple data types.
# 2:>uses more memory.
# 3:>easy to modify.
# -----------------------------------------------
# array:
# 1:>collect items of same data type.
# 2:>uses less memory.
# 4:>difficult to modify.
# ------------------------------------------------