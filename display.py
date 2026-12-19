from data import*
def search_employee(employee_id):
    for employee in entreprise:
        if employee['employee_id']==employee_id:
            return employee
    return None
def display_highest_paid():
     high_salary=max( entreprise,key=lambda employee : employee["salary"])    
     return high_salary
def display_employees ():
    for employee in entreprise:
        print(f"Employee ID: {employee['employee_id']},Nom :{employee['full_name']},Département :{employee['department']},Position : {employee['position']},Slaire :{employee['salary']}")

 


def display_top_department():
    c=[]
    for i in entreprise:
       c.append(i['department'])
    s=0
    top_dept=''
    for j in c :
        c.count(j)>s
        s=c.count(j)
        top_dept=j
    print(f"le grand departement est {j} par {s} employé ")
    

        


    


display_top_department()



        