#Pallindrome
print('12 Shrutika')
num=int(input('Enter a number:'))
ac_num=num
rev_num=0
while (num>0):
    rem=num%10
    rev_num=rev_num*10+rem
    num=num//10
print('Reverese num:',rev_num)
if ac_num==rev_num:
    print(ac_num,'is Palindrome')
else:
    print(ac_num,'is not Palindrome')
