print("Enter what you want to check if it is a palindrome")
str=input()
str=str.upper
backwards = str[ : -1]

if(str == backwards):
    print(str,"is palindrome")