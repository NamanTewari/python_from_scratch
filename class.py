# class student:
#     name = "Naman Tewari"

# s1 = student()
# print(s1.name)


# Constructor in python
# class student:
#     def __init__(self):
#         print("Constructor is called automatically")
    
#     name = "Naman Tewari"


# s1 = student()
# print()
# print(s1.name)

# parameterised constructor

class student:
    
    college_name = "VIT"

    def __init__(self, name , marks):
        self.name = name
        self.marks = marks

s1 = student("Naman Tewari" , 98)
# print(s1.name , s1.marks , s1.college_name)
s2 = student("Arjun" , 30)
print(s2.college_name)
    
