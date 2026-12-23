from data import*
def search_employee(employee_id): # fonction permet de trouver l'employee a partrtir de id 
    for employee in entreprise:
        if employee['employee_id']==employee_id :
         return employee
    else :
          print("n'est pas existe")
def display_highest_paid(): # fonction permet de trouver le salaire le plus élevée
    
    max=entreprise[0]['salary']
    for employee in entreprise :
        if employee['salary']>max:
         max==employee['salary']
    
    for employee in entreprise:
        if employee['salary']==max:
             
           return employee
        

    
def display_employees (): # fonction permet de afficher tous les employee 
    for employee in entreprise:
        print(f"Employee ID: {employee['employee_id']},Nom :{employee['full_name']},Département :{employee['department']},Position : {employee['position']},Slaire :{employee['salary']}")

 


def display_top_department(): # fonction permet d'afficher le département ayant le plus grand effectif.
    c=[]
    for i in entreprise:
       c.append(i['department'])
    s=0
    top_dept=''
    for j in c :
       if  c.count(j)>s :
          s=c.count(j)
          top_dept=j
    for i in set(c) :
        if c.count(i)==s :
         print(f"le grand departement est {i} par {s} employé ")
 
 
 