from data import *

def existe(employee_id): # fonction pour l'existance d'un emplyer
    global entreprise
    for i in range(len(entreprise)):
        if entreprise[i]["employee_id"]==employee_id:
            return -1
    return 1

def controle_de_salaire(salary): # fonction pour controler le salaire 
    if salary >=0 :
        return True
    return False

def controle_id(employee_id): # fonction pour controler l'id de l'employee
    global entrprise 
    if len(employee_id)>=2 and employee_id[:2].isalpha() and employee_id[:2].isupper():
        return 'vrai'
    return 'faux'

def add_employee(employee): # fonction pour ajouter un employer
    global entreprise
    employee_id=input("choisir l'id de l'employee : ")
    full_name=input("choisir le nom de l'employee :")
    department=input("choisir departement de l'employee :")
    position=input("choisir la position de l'employee :")
    salary=input("choisir le salaire de l'employee : ")
    employee ={"employee_id":employee_id,"full_name":full_name,
                "department":department,"position":position,"salary":salary
                }
    id=controle_id(employee_id)
    ex=existe(employee_id)
    salaire=controle_de_salaire(salary)
    if id =='faux':
        print(f"ERREUR !! . {employee_id} invalide")
    elif ex==-1 :
        print("Impossible d'ajouter cet employer . il existe dans la liste")
    elif salaire==True :
        entreprise.append(employee)
        print("l'employee est ajoute")
    else:
        print("impossible d'ajouter cet employee . tu choisi une valeur de salaire negative")

        
def delete_employee(employee_id): # fonction pour suprimer un employer 
    global entreprise
    if len(entreprise)>0 :
        id=controle_id(employee_id)
        ex=existe(employee_id)
        if id =='faux':
            print(f"ERREUR !! . {employee_id} invalide")
        elif ex==1 :
            print("impossible de suprimer cet employer . l'employer n'existe pas dans la liste")
        else:
            for i in range(len(entreprise)):
                if entreprise[i]["employee_id"]== employee_id:
                    entreprise.pop(i)
                    print("l'employer est suprime" )
    elif len(entreprise)==0 :
        print("impossible de supprimer quelqu'un . la liste est vide")

def update_salary(employee_id, new_salary): # fonction pour modifier le salaire de l'employer
    global entreprise
    if len(entreprise)==0 :
        print("impossible de supprimer quelqu'un . la liste est vide")
    else:
        id=controle_id(employee_id)
        ex=existe(employee_id)
        if id=='faux':
            print(f"ERREUR !! . {employee_id} invalide")
        elif ex==1 :
            print("impossible de modifier quelque chose dans la liste . l'employee a recherche n'est existe pas dans la liste")
        else:
            for i in range(len(entreprise)) :
                if entreprise[i]["employee_id"] == employee_id:
                    salaire=controle_de_salaire(entreprise[i]["salary"])
                    if salaire==False:
                        print(f"impossible de modifiee le salaire de l'employer . {entreprise[i]["salary"]} est negative ")
                    elif new_salary>=0 :
                            entreprise[i]["salary"]=new_salary
                            print("le salaire d'employee est modifier")
                    elif entreprise[i]["salary"]>=new_salary:
                            entreprise[i]["salary"]-=new_salary
                    else:
                            entreprise[i]["salary"]=entreprise[i]["salary"]
                            print(f"ERREUR !! . {entreprise[i]["salary"]} est inferieur a {new_salary} , impossible de modifier le salaire d'employee ,")

                else:
                    print("impossible de modifiee le salaire de l'employer")