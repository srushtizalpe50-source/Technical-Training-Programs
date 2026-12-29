fruit={}  #{'Apple:1,'Banana':1,'apple':1}
def addone(index):
    if index in fruit:
        fruit[index]+=1
    else:
        fruit[index]=1
addone('Apple')
addone('Banana')
addone('apple')
print(len(fruit))
#3

arr={} #{1:2,'1:2}
arr[1]=1
arr['1']=2
arr[1]+= 1
print(arr)
sum=0 #4
for k in arr: #1
    sum += arr[k]
print(sum)
#4
# 1 ki value last mein 2 hota hein kyuki vaha pe 1 addd ho raha haii


my_dict={}
my_dict[1]=1
my_dict['1']=2
my_dict[1.0]=4
print(my_dict)
sum=0
for k in my_dict:
    sum+= my_dict[k]
    print(sum)
    #6

my_dict={}
my_dict[1]=1
my_dict['1']=2
my_dict[1.1]=4
print(my_dict)
sum=0
for k in my_dict:
    sum+= my_dict[k]
    print(sum)
    #7

my_dict={}
my_dict[(1,2,4)]=8
my_dict[(4,2,1)]=10
my_dict[(1,2)] =12
sum=0
for k in my_dict:
    sum+= my_dict[k]
print(sum)
print(my_dict)
#30{(1,2):12,(4,2,1):10,(1,2,4):8} because we have question in tuple  format so the ans will also be like that

dict=={'c':97,'a':96,'b':98}
for _ in sorted (dict):
    print(dict[_])
#96 98 97

var=23
pi=3.14
name='srushti zalpe'
status=True
print(id(var))
print(id(pi))
print(id(name))
print(id(status))