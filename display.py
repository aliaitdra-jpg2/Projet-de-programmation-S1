from data import*
def search_employee(employee_id):
    for employee in entreprise:
        if employee['employee_id']==employee_id:
            return employee
    else :
        print("n'est pas existe")
def display_highest_paid():
    c=[]
    for employee in entreprise:
        c.append(employee['salary'])
    max=0
    for i in c :
        if c[i]>c[i+1]:
         max=c[i]
    
    for v in c :
        if c[i]==max and c[i]==employee['salary']:
            print(f"employee{employee['employee_id ']}\n,le nom:{employee['full name']}\n,departement :{employee['position']}\n,le post:{employee['position']}\n, le salaire:{employee['salary']}\n")

        

    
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
       if  c.count(j)>s :
          s=c.count(j)
          top_dept=j
    for i in c :
        if c.count(i)==s :
          print(f"le grand departement est {j} par {s} employé ")
 
 
 
display_highest_paid()
display_employees ()