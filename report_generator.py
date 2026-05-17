student_name = str(input ("Enter student name: "))
backend_marks = int(input ("Enter Backend marks: "))
frontend_marks  = int(input ("Enter Frontend Marks: "))
design_marks = int(input ("Enter Design Marks: "))


def calculate_average (frontend_marks,backend_marks,design_marks):
    average = (frontend_marks+backend_marks+design_marks)/3
    return average

def get_grade(average):
    if average  > 90:
        return(" A")
    elif average > 80:
        return(" B")
    elif average > 70:
        return(" c")
    elif average > 60:
        return(" D")
    elif average >50:
        return(" E")
    else:
        return("Needs improvement")  
calculated_avg = calculate_average(frontend_marks, backend_marks, design_marks)
Grade = get_grade(calculated_avg)


def student_report(name, frontend, backend, design, average,Grade):
    report ={" Name": name,"Frontend": frontend, "Backend": backend,"Design": design,"Average": average, "Grade": Grade}
    
    return report
student_dict = student_report(student_name, frontend_marks, backend_marks, design_marks,calculated_avg ,Grade)
print(student_dict) 