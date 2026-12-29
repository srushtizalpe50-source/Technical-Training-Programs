print(complex(3))
print(complex(12.5))
print(complex(True))
print(complex(False))
print(complex("5"))
print(complex("5.6"))
print(complex(5,-3))
print(complex(True,False))


print(bool(0)) #False
print(bool(1)) #True
print(bool(15)) #True
print(bool(3.14)) #True
print(bool(0.0)) #False
print(bool(1+2j)) #True
print(bool(0+0j)) #False
print(bool(-1)) #True
print(bool(False)) #False
print(bool(True)) #True



#rstrip()===>To remove spaces at right hand side
#lstrip()===>To remove spaces at left hand side
#strip()===>To remove spaces at both sides
programming =input("Enter your programming Name: ")
p_name=programming.strip()
if p_name=="Python":
    print("p_name")
elif p_name=="Java":
    print("p_name")
elif p_name=="Cpp":
    print("p_name")
else:
    print("Wrong programming name")


x=['A','B','C']  
y=['A','B','C']  
print(x==y) #True
print(x==z)
print(x !=z)