# tuples are immutable data type in python
a=(1,2,3,4)
print("this is an tuple items: ",a)
print(" type of a tuple",type(a)) # o/p = tuple
b=() # empty tuple
print("this is an empty tuple ",b)
c=(1,)
print("this is an sigular item tuple",c)
# a tuple item can be diffrent values 
d=("apple",200,1.5,True)
print("this is an non homogeneous tuple iems : ",d)
# tuples items are immuttable
# access to tuple
print("first value of d is : ",d[0])
# tuple methods
# count method
num=d.count(200)
print(" occurance of 200 item in d tuple is : ",num)
# 
position = d.index(True)
print(" this used to find index postion of item in tuple :",position)
e = (1,2,3)
f=(4,5,6)
concat=e+f
print("this is tuple conacatination : ",concat)

my_tuple=(1,2,3,4,2,44)
print(" this use to find an item exist or not (true/false)",2 in my_tuple)
print(" returns the length of my_tuple is : ", len(my_tuple))
print("this returns the minimum value in tuple",min(my_tuple))
print("this returns max value in tuple",max(my_tuple))
sliceing = my_tuple[0:3]
print("subset of my tuple is ",sliceing)
t1=(1,2,3)
x,y,z=t1
print(" unpacking of tuple",x,y,z)