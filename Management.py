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

def add_employee(employee): # fonction pour ajouter un employer
    global entreprise
    ex=existe(employee["employee_id"])
    salaire=controle_de_salaire(employee["salary"])
    if ex==-1 :
        print("Impossible d'ajouter cet employer . il existe dans la liste")
    elif salaire ==True :
        entreprise.append(employee)
        print("l'employer est ajoute")
    else :
        print("Impossible d'ajouter cet employer .  la valeur de salaire est negative")

def delete_employee(employee_id): # fonction pour suprimer un employer 
    global entreprise
    if len(entreprise)>0 :
        ex=existe(employee_id)
        if ex==1 :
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
    ex=existe(employee_id)
    if len(entreprise)==0 :
        print("impossible de supprimer quelqu'un . la liste est vide")
    elif ex==1 :
            print("impossible de modifier quelque chose dans la liste . l'employer a recherche n'est existe pas dans la liste")
    else:
        for i in range(len(entreprise)):
            c=0
            if entreprise[i]["employee_id"] == employee_id:
                if entreprise[i]["salary"] >=0 and new_salary>=0:
                    c+=new_salary
                    c=entreprise[i]["salary"]
                    print("le salaire d'employer est modifier")
                else:
                    print("impossible de modifier le salaire de l'employer")
            else:
                print("impossible de modifier le salaire de l'employer")