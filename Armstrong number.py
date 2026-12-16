#Armstrong number
print('12 Shrutika')
num=int(input('Eneter a number :'))
ac_num=num
p=len(str(num))         # to count number digits 
total=0
while num>0:
    digit=num%10        # to get last digit 
    total=total+digit**p
    num=num//10         # to update number
print('Sum of the given digits :',total)
if ac_num==total:
    print(ac_num,'is a Armstrong number')
else:
    print(ac_num,'is not a Armstrong number')
