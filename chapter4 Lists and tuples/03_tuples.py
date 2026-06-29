#tuple is immutable data type
a=(1,34,65,778,9,"rohan","shivam")
print(a)
print(type(a))

#tuple methods
no=a.count(65)
print(no)

i=a.index(65)
print(i)

repeated=a*2
print(repeated)

print(len(a))

slice=a[1:4]
print(slice)


p=(1,3,5) #unpacking
a,b,c=p
print(a,b,c)

