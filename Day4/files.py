f=open('data.txt','a')
f.write(' from srm')



image=open('spartan.jpg','rb')
f=image.read()
imag_image=open('new_image.jpg','wb')
imag_image.write(f)




import os
os.remove('new_image.jpg')


try:
    lst=[3,6,7,8]
    lst[6]
except:
    print('something went wrong')
    


class employee:
    def __init__(self,name,age,salary):
        self.name=name
        self.age=age
        self.salary=salary

def get_details(self):
    print('the emp name is',self.name,'salary',self.salary)
e1=employee('saro',23,5665675)
e2=employee('saho',28,56675)
e1.get_details()
e2.get_details()


