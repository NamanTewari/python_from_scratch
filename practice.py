# make a class and find avg marks of any one of the student
class student:
    def __init__(self , name , marks):
        self.name = name
        self.marks = marks
    
    def get_avg(self):
        sum = 0;
        for i in self.marks:
            sum +=i
        print("The avg marks of " ,self.name ," = " ,sum/3)

s1 = student("naman" , [90 , 80 ,70])
s1.get_avg()
