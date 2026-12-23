from data import *

def existe(employee_id): # fonction pour l'existance d'un emplyee
    global entreprise
    controle=controle_id(employee_id)
    if controle =='faux':
        print(f"ERREUR !! . {employee_id} est invalide")
    else:
        for i in range(len(entreprise)):
            if entreprise[i]["employee_id"]==employee_id:
                return -1
        return 1

def controle_de_salaire(salary): # fonction pour controler le salaire 
    if salary >=0 :
        return True
    return False

def controle_id(employee_id): # fonction pour controler l'id de l'employee
    global entreprise 
    if len(employee_id)==8 and employee_id[2:].isdigit() and employee_id[:2].isalpha() and employee_id[:2].isupper():
        return 'vrai'
    return 'faux'

def add_employee(employee): # fonction pour ajouter un employee
    global entreprise
    employee_id=input("choisir l'id de l'employee , il faut respecter la forme de l'id . exemple (HG345667): ")
    full_name=input("choisir le nom de l'employee :")
    department=input("choisir departement de l'employee :")
    position=input("choisir la position de l'employee :")
    salary=float(input("choisir le salaire de l'employee : "))
    employee ={"employee_id":employee_id,"full_name":full_name,
                "department":department,"position":position,"salary":salary
                }
    id=controle_id(employee_id)
    ex=existe(employee_id)
    salaire=controle_de_salaire(salary)
    if id =='faux':
        print(f"ERREUR !! . {employee_id} est invalide")
    elif ex==-1 :
        print("Impossible d'ajouter cet employer . il existe dans la liste")
    elif salaire==True :
        entreprise.append(employee)
        print("l'employee est ajoute")
    else:
        print("impossible d'ajouter cet employee . tu choisi une valeur de salaire negative")

        
def delete_employee(employee_id): # fonction pour suprimer un employee 
    global entreprise
    if len(entreprise)>0 :
        id=controle_id(employee_id)
        ex=existe(employee_id)
        if id =='faux':
            print(f"ERREUR !! . {employee_id} est invalide")
        elif ex==1 :
            print("impossible de suprimer cet employer . l'employee n'existe pas dans la liste")
        else:
            for i in entreprise:
                if i["employee_id"]== employee_id:
                    entreprise.remove(i)
                    print("l'employer est suprime" )
    else :
        print("impossible de supprimer quelqu'un . la liste est vide")

def update_salary(employee_id, new_salary): # fonction pour modifier le salaire de l'employee
    global entreprise
    if len(entreprise)==0 :
        print("impossible de modifier le salaire . la liste est vide")
    else:
        id=controle_id(employee_id)
        ex=existe(employee_id)
        if id=='faux':
            print(f"ERREUR !! . {employee_id} invalide")
        elif ex==1 :
            print("impossible de modifier quelque chose dans la liste . l'employee a recherche n'est existe pas dans la liste")
        else:
            m=False
            for i in range(len(entreprise)) :
                if entreprise[i]["employee_id"] == employee_id:
                    m=True
                    salaire=controle_de_salaire(entreprise[i]["salary"])
                    if salaire==False:
                        print(f"impossible de modifiee le salaire de l'employer . {entreprise[i]["salary"]} est negative ")
                    elif new_salary>=0 :
                            while True :
                                # Menu de modification
                                print("===================================================")
                                print("\t Taper 1 pour ajouter le nouveau salaire a l'ancien salaire.")
                                print("\t Taper 2 pour soustraire le nouveau salaire de l'ancien salaire.")
                                print("\t Taper 3 pour remplacer l'ancien salaire par le nouveau salaire.")
                                print("===================================================")
                                value=input("Taper une valeur de 1 jusqu'a 3 , (1-3) :")
                                match value :
                                    case "1" :
                                        entreprise[i]["salary"]+=new_salary
                                        print("le salaire est modifie ")
                                        return
            
                                    case "2":
                                        entreprise[i]["salary"]-=new_salary
                                        print("le salaire est modifie ")
                                        return
                                    case "3":
                                        entreprise[i]["salary"]=new_salary
                                        print("le salaire est modifie ")
                                        return
                                    case _:
                                        print("Votre choix n'existe pas , les choix disponibles: (1-3) ")
                                        
                    else:
                        print(" ATTENTION !!!!  .la valeur de nouveau salaire est negative")
                        # Menu de modification
                        print("\t Taper 1 pour taper une nouvelle valeur de le nouveau salaire ")
                        print("\t Taper 2 pour travailler avec l'oppose de la valeur de la nouvelle salaire entree")
                        choix=int(input("choisir votre choix (1-2): "))
                        if choix==1:
                            continue
                        else:
                            while True :
                                # Menu de modification
                                print("===================================================")
                                print(f"\t Taper 1 pour ajouter l'oppose de nouveau salaire ({-new_salary}) a l'ancien salaire.")
                                print("\t Taper 2 pour soustraire le nouveau salaire de l'ancien salaire.")
                                print(f"\t Taper 3 pour remplacer l'ancien salaire par l'oppose de nouveau salaire ({-new_salary}).")
                                print("===================================================") 
                                v=input("Taper une valeur de 1 jusqu'a 3 , (1-3) :")
                                match v :
                                    case "1" :
                                        entreprise[i]["salary"]+=-new_salary
                                        print("le salaire est modifie ")
                                        return
                                    case "2":
                                        if entreprise[i]["salary"] < -new_salary:
                                            print(f"ERREUR !! . {entreprise[i]["salary"]} est inferieur a {-new_salary} , impossible de modifier le salaire d'employee ,")
                                        else:
                                            entreprise[i]["salary"]+= new_salary
                                            print("le salaire est modifie ")
                                            return
                                    case "3":
                                        entreprise[i]["salary"]= -new_salary
                                        print("le salaire est modifie ")
                                        return
                                    case _:
                                        print("Votre choix n'existe pas , les choix disponibles: (1-3) ")        

            if m==False:
                print("Impossible de modifier le salaire de l'employee")