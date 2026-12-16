#fabonicci series
print('12 Shrutika')
t=int(input('Eneter a number :'))
a,b=0,1
print(a, end=' ')
for i in range(t):
    a,b=b,a+b
    print(a,end=' ')

