# Practise these 15 programs:

# 1. Reverse string and number.
#  for string
# s = "aditya"
# print(s[::-1])
# # for number
# n = 17012005
# rev = 0
# while n > 0:
#     rev = rev *10 + n % 10
#     n = n // 10
# print(rev)
# 2. Palindrome.

# s = "madam"
# if s == s[::-1]:
#     print("palindrome")
# else:
#     print("not palindrome")

# 3. Prime number.
# n = int(input("enter any  number :- "))
# if n <= 1:
#     print("not prime")
# else:
#     for i in range (2,int(n**0.5)+1):
#         if  n % i == 0:
#             print("not prime")
#             break
#         else:
#             print("it is prime number ")
#             break

# 4. Fibonacci series.

# n = 10
# a,b= 0,1
# for i in range(n):
#     print(a,end=" ")
#     a,b = b,a+b

# 5. Factorial.
n = int(input("enter any number : "))
fact = 1
for i in range(1, n+1):
    fact = fact * i
print(fact)

# 6. Armstrong number.

# 7. Second-largest number.
# 8. Remove duplicates.
# 9. Character frequency.
# 10. Anagram.
# 11. Missing number.
# 12. Find duplicate elements.
# 13. Sort an array.
# 14. Count vowels.
# 15. Find maximum and minimum.