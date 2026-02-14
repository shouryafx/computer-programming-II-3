str=input("Enter the string here")
length=len(str)
a=str.count('a')
b=str.count('e')
c=str.count('i')
d=str.count('o')
e=str.count('u')
sum=a+b+c+d+e
c=length-sum
print("Total length is",length)
print("number of vowels",sum)
print("number of consonants",c)
