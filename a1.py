n1=[12,23,28,15,14]
n2=[25,6,9,8,12]
sum=map(lambda x,y:x+y,n1,n2)
print(list(sum))

#activity2

list1=[10,30,20,50,40]
def cube(n):
    return n*n*n
r=list(map(cube,list1))
print(r)
