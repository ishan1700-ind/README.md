num_student = int(input("Enter number of students :=> "))
names = []

for i in range(num_student):
    name = input(f"Enter name of student {i+1}  :=>")
    print("        ")
    names.append(name)
    marks1 = int(input(f"Enter marks for subject 1 :=>"))
    marks2 = int(input(f"Enter marks for subject 2 :=>"))
    marks3 = int(input(f"Enter marks for subject 3 :=>"))

    print(" --- Report card --- ")
    print("Name :",name)
    print("Marks :",[marks1,marks2,marks3])
    total = (marks1 + marks2 + marks3)
    if total >= 250:
        print("Grade : A")
    elif total >= 200:
        print("Grade : B")
    elif total >= 150:
        print("Grade : C")
    else :
        print("Fail")
    avg = total / 3
    print("Average :",avg)


