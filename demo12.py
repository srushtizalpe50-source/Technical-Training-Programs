x=['A','B','C']  
y=['A','B','C']  
z=[1,2,3,4]
print(x==y) 
print(x==z)
print(x != z)

a=50
b=30
c=20
d=10
print((a+b)*c/d)
print((a-b)*(c/d))
print(a+(b*c)/d)

for i in range(1,11):
    print(i*2,'',i*3,'',i*4,'',i*5,'',i*6,'',i*7,'',i*8,'',i*9,'',i*10)

for i in range(1,11):
    print(i*2,'',i*3,'',i*4,'',i*5,'',i*6,'',i*7,'',i*8,'',i*9,'',i*10)
print()
for i in range(1,11):
    print(i*11,'',i*12,'',i*13,'',i*14,'',i*15,'',i*16,'',i*17,'',i*18,'',i*19,'',i*20)

for i in range(1,11,2): 
    print(i)  

for i in range(10,1,-2): 
    print(i)  
   
#Task ---->
   # Write a proggram to accept three paper marks and calculate total marks, percentage and display and check if percentage is greater than equal to65 andgenderis male so he is eligible else not eligible.
    
p1=int(input("enter p1 marks"))
p2=int(input("enter p2 marks"))
p3=int(input("enter p3 marks"))
total = p1=p2+p3
percentage=total/3.0
print("Total marks=",total)
print("Percentage=",percentage)
gender=input("Enter gender M/F")
if percentage>=65 and gender == 'M':
    print ("candidate eligibble")
else:
    print("not eligible")
    
