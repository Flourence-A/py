#arithmetic operator
a=3
b=4
c=a+b
d=a*b
e=a-b
print(c)
print(d)
print(e)
b+=3
print(b)
c-=2
print(c)

#comparison operators
f=5>7
print(f)
g=c>=5
print(g)
h=c==5
print(h)

#logical operators
e=True or False
print(e)

#truth table of 'or'
print("True or False is", True or False)
print("True or True is", True or True)
print("false or True is", False or True)
print("False or False is", False or False)

#truth table of 'and'
print("True and False is",True and False)
print("True and True is",True and True)
print("False and False is",False and False)
print("false and True is",False and True)

print(not(True))