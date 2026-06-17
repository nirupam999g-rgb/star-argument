'''a=[2,3,4,5,6,7]
print(a)
print(type(a))
print(*a)

a=(2,3,4,5,6,7)
print(a)
print(type(a))
print(*a)

a={2,3,4,5,6,7}
print(a)
print(type(a))

a={"name":"pooja","year":2026,'month':6}
print(a)
print(*a)
print(type(a))

a="codegnan"
print(a)
print(*a)

a,*b,c=2,3,4,5,6,7,8,9,10
print(a)
print(*b)
print(c)

*a,b,c="codegnan"
print(*a)
print(b)
print(c)

#variable length arguments
#variable length arg are automatically stored in tuple and we use * arg
def check(*a):
    print(a)
    print(type(a))
check()
check(2,3,4,5,6,7)
b=[3,4,5,6,7]
check(*b)
c=(9,10,11)
check(*c)
d={5,6,7,8,9}
check(*d)
e={"year":2026,"month":"june"}
print(*e)'''

'''def check1(*a):
    d=1#creating a variable
    print(a)
    print(type(a))
    for i in a:
        if type(i) in (int,float):
            d=d+i
        print(d)
check1()
check1(2,3,4,5,6)
check1(3,4.5,2.3,6.2)
check1(2,3,4,5,2.3,4.5,'pooja')'''

def ticket(n):
    gen=input("enter gender")
    if gen=="male":
        age=int(input("enter age"))
        if age>=60:
            print("sr citizen so price :",0.7*n)
        else:
            print("normal citizen price :",n)
    if gen=="female":
        age=int(input("enter age"))
        if age>=60:
            print("female sr citizen so price",0.5*n)
        else:
            print("female, so price",0.7*n)
while True:
    n1=int(input("enter price"))
    ticket(n1)
