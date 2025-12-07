l1={10,20,30,40,50}
l2={"s","h","r","e","a"}
r=list(zip(l1,l2))
print(r)

#activity2
x=[10,20,30,40,50]
y=["s","h","r","e","a"]
for a,b in zip(x,y[::-1]):
    print(a,b)
