num=int(input('Enter a number:'))
fact=1
for i in range(num,0,-1): # 5,4,3,2,1
    fact=fact*i           #1st iteration i=5 1*5=5
                          #2nd iteration i=4 4*5=20
                          #3rd iteration i=3 20*3=60
                          #4th iteration i=2 60*2=120
                          #5th iteration i=1 120*1=120   
print('Factorial of :',num,'=',fact)
