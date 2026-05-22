a=1,2,3,4,5,6,7
print(type(a))
a=1,
print(type(a))
#list
a=[]
print(type(a))
a=[1,2,3,4,5]
print(type(a))
a=list((1,2,3,4,5))
print(type(a))
#tuple
b=()
print(type(b))
b=(2,4,5,6,7,8,9)
print(type(b))
b=tuple([3,6,9,12])
print(type(b))
#empty set not possible
c={100,200,300}
print(type(c))
c=set()
print(type(c))

#dictionary
d={"name":"sanjai","age":17}
print(type(d))

#list mutable
list=["sanjai",1107,2,"python"]
print(list)
list.append(1000)
print(list)

#strings immuatble
strings="holaa"
print(strings)
print(strings.capitalize())

d=["name","sanjai","age",17]
print(type(d))

d=("name","sanjai","age",17)
print(type(d))

#list functions
l=["sanjai","python","rithika","pranav",200,25,6]
print(l)
l.append(150)
print(l)
print("index",l)
#l.clear()
print(l)
z=l.copy()
print("new list",z)
print(l.count("sanjai"))
o=[2,4,6,8,10]
l.extend(o)
print(l)
l.insert(2,"yooo")
print(l)
#remove last element
l.pop()
print(l)
l.remove("yooo")
print(l)
l.reverse()
print(l)

a=[10,109,90,50,60]
a.sort()
print(a)
