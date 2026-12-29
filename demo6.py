a=[1,2,3,4,5]
print(a[3:0:-1])
#[4,3,2]matlab index 3 se start hoga aur 0index se pahile stop hoga aur -1 se decrement hoga

def func(value,values): #[44,2,3]
    var=1
    values[0]=44
t=3
v=[1,2,3]
func(t,v)
print(t,v[0])
#3 44
#because first the func block is exdxecuted and then it transfer the value of t and v to def func(value,values) and then the value of v[0] is changed to 44 but the value of t is not changed 

arr = [[1,2,3,4],
       [4,5,6,7],
       [8,9,10,11],
       [12,13,14,15]]
for i in range(0,4):
    print(arr[i].pop())
    #4 7 11 15
#because 0 is less than 4 so the loop will run 4 times and in each iteration the last element will be pop out



def f(i,values=[]):
    values.append(i)
    print(values)
    #return values
f(1)#calling function
f(2)
f(3)
#[1] [1,2] [1,2,3]

arr=[1,2,3,4,5,6]
for i in range(1,6):#i=6
    arr[i-1]=arr[i]
for i in range(0,6):
    print(arr[i],end="")
    #2 3 4 5 6 6

a={(1,2):1,(2,3):2,(4,5):3}
print(a[4,5])


