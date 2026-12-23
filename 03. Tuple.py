#tuple
x = (12,14,65,"Red","Blue","Pink")
#indexing
print(x[3])
#slicing
print(x[0:2])
#length
print(len(x))
print(type(x))
#Typecasting
t = list(x)
t[1] = 10
t = tuple(x)
print(x)
#one term item
s = ("red",)
print(s)
r = ("blue","Green")
print(s+r)
#sorted
p = (6,3,8,35,23,8,3,12,23,18)
a = sorted(p)
print(a)
#Nested
nestedt = (1,2,("Blue","Green"),(4,9),("pink",(8,9)))
print(nestedt[1])
print(nestedt[2][0])
print(nestedt[2][1])
print(nestedt[3][0])
print(nestedt[3][1])
print(nestedt[4][0])
print(nestedt[4][1][0])
print(nestedt[4][1][1])

#Output:
#Red
#(12, 14)
#6
#<class 'tuple'>
#(12, 14, 65, 'Red', 'Blue', 'Pink')
#('red',)
#('red', 'blue', 'Green')
#[3, 3, 6, 8, 8, 12, 18, 23, 23, 35]
#2
#Blue
#Green
#4
#9
#pink
#8
#9
