target=4
lst=[1,2,3,4,5]
if target in lst:
    print('value is there')
else:
    print('not there')


str='banana'
count=str.count('a')
print('the number of occurence of A is :', count)



def reverse(str1):
    str2=''
    for i in str1:
        str2=i+str2
    if (str2==str1):
        print('this is palindrome')
    else:
        print('not palindrome')
x=input('enter a string:')
reverse(x)


x=int(input('enter the number to find factorial '))
fact=1
for i in range(1,x+1):
    fact=fact*i
print('the factorial of ',x,' is ',fact)


s=0
for i in range(0,200,2):
    if i%2==0:
        s+=(i**2)
print('the sum of square of even num is: ',s)




