# a = {}
# b = {1:10,2:20,3:30}
# print(type(a))
# print(type(b))

# b = {1:10,2:20,3:30}

# l = {1,2,3}

# print(b[2]) #Use keys as index to print their values

# b = {"a":10,"d":20,"b":30}
# b["d"] = 200
# print(b["d"])

# #duplication of values:
# b = {"a":10,"d":10,"b":10}
# print(b["d"])

#The dict() constructor:
# b = {"a":10,"d":20,"b":30}
# d = dict(name = 120,age = "aman" ,gender = "Male")
# c = dict([("name","aman"),("age",21),("Gender","Male")])
# print(b)
# print(d)
# print(c)

#Dictionary Traversing:

# a = {10:100,20:200,30:300,40:400}

# for i in a : #Targets each key
#     print(i)#keys
#     print(a[i])#Values

# for i in a.values():
#     print(i) #prints values as output.

#Dictionary Methods:
# help(dict)

a = {10:100,20:200,30:300,40:400}
b = {50:500 , 60 : 600 , 70:700 , 80 : 800}
print(a[10])
print(a.get(20))
print(a.items()) #prints all items
print(a.keys()) #prints only keys
popped = print(a.pop(20)) #prints value removing key
print(a.popitem()) #prints value removing key and value from last
a.setdefault(22,2200)
print(a)
a.update(b)
print(a)