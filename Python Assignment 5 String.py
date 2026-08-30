#A. Write a Python program to print the following sentence:
#Welcome to Python Programming
#Find the Length of a String
#Write a program to convert a string into uppercase and lowercase.
#Write a program to reverse a string.
#Write a program to count the number of vowels in a string.

str=("Welcome to Python Programming")
print(str)
print(len(str))
print(str.upper(), str.lower())
print("Converting to lowercase",str.lower())
print("Reverseing a string",str[::-1])
print("Vowels count",str.count("a"), str.count("e"),
      str.count("i"), str.count("o"), str.count("u"))

#B.Check Whether a String is Palindrome
#Write a program to check whether a string is a palindrome.

str=input("Enter the word: ")
if str.lower()==(str[::-1].lower()):
         print(str,"is a palindrome")
else:
    print(str, "is not a palindrome")
