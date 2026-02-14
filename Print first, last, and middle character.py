str=input("Enter the string here")
words= str.split()
str="".join(words)
a=len(str)
print(str[0])
print(str[a-1])
if a%2!=0:
    print(str[a//2])
else :
    print("the string has no middle letter")
