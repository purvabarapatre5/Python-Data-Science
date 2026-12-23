#List
a = [13 , 12 , 17 , 'A' , 'Clear', 'Rollno']
#append
x = a.append("branch")
print(a)
#extend
y = a.extend('b')
print(a)
#insert
z = a.insert(3,'b')
print(a)
#remove
p = a.remove(13)
print(a)
#pop
p = a.pop(5)
print(a)
#length
y = len(a)
print(y)
#copy
y = a.copy()
print(y)

#output:
#[13, 12, 17, 'A', 'Clear', 'Rollno', 'branch']
#[13, 12, 17, 'A', 'Clear', 'Rollno', 'branch', 'b']
#[13, 12, 17, 'b', 'A', 'Clear', 'Rollno', 'branch', 'b']
#[12, 17, 'b', 'A', 'Clear', 'Rollno', 'branch', 'b']
#[12, 17, 'b', 'A', 'Clear', 'branch', 'b']
#7
#[12, 17, 'b', 'A', 'Clear', 'branch', 'b']
