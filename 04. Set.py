#Set
a = {12,34,56,"Red","green","Blue"}
print(a)
#for loop
for i in a:
    print(i)
#typecasting
x = [12.133,67,8,5,'red']
t = set(a)
print(t)
#add
t = a.add("pink")
print(a)
#update
t = a.update('4','a')
print(a)
#remove
t = a.remove(12)
print(a)
#discard
t = a.discard(56)
print(a)
#pop
t = a.pop()
print(a)
#clear
t = a.clear()
print(a)

#Output:
#{34, 'green', 'Red', 'Blue', 56, 12}
#34
#green
#Red
#Blue
#56
#12
#{34, 'green', 'Red', 'Blue', 56, 12}
#{34, 'green', 'Red', 'Blue', 56, 12, 'pink'}
#{'a', 'Red', 12, 'pink', 'green', 34, '4', 'Blue', 56}
#{'a', 'Red', 'pink', 'green', 34, '4', 'Blue', 56}
#{'a', 'Red', 'pink', 'green', 34, '4', 'Blue'}
#{'Red', 'pink', 'green', 34, '4', 'Blue'}
#set()
