# problems 2:
def check_even_or_odd(number):
    if number % 2 == 0:
        print(f"{number}is even")
    else: 
        print(f"{number}is odd") 
        
# problem 3:
def factorial(n):
    if n<0:
      return"factorial is not drfined for negative numbers."
    elif n == 0 or n == 1:
     return 1
    else:
         result = 1
         for i in range (2,n+1):
             result*=i
             return
    print(factorial('n1')) 
         
# problem 4:
def factorial(n):
    if n == 0 or n == 1:
         return 'A'    
    elif 'b>=a' and 'b>=c':
        return 'B'
    else:
        return 'C'
print( "largest_of_three" ("n1,n2,n3")) 
    
# problem 5:
def reverse_string(s):
    return s[::-1]
print(reverse_string(str))  

# proble 6:
def count_vowels(word):
    vowels= "aeiouAEIOU"
    count = 0
    for char in word:
        if char in vowels: 
            count += 1
    return count
print(count_vowels("programming"))


 