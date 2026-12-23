
from Management import*
from data import*
from display import*

def display_menu():  # Fonction pour afficher le menu des choix possibles 
    print("==========  Employee Management System  ==========")
    print("\t 1. Ajouter un employé ")
    print("\t 2. Supprimer un employé ")
    print("\t 3. Rechercher un employé  ")
    print("\t 4. Afficher le salaire le plus élevé  ")
    print("\t 5. Afficher tous les employés  ")
    print("\t 6. Modifier un salaire  ")
    print("\t 7. Afficher le département le plus représenté ")
    print("\t 0. Quitter")
    print("==================================================")
    return input("Saisir votre choix (0-7): ")

def main():   #Fonction qui permet à l'utilisateur de choisir un choix et voir le résultat de leur choix
    charger_entreprise()
    while True:
        choix = display_menu()
        match choix:
            case "1":
                employee = ""
                add_employee(employee)
            case "2":
                employee_id = input("Taper l'employée_ID :")
                delete_employee(employee_id)
            case "3":
                employee_id = input("Taper l'employée_ID :") 
                print(search_employee(employee_id))
            case "4":
                print(display_highest_paid())
            case "5":
                display_employees ()
            case "6":
                employee_id = input("Taper l'employée_ID : ")
                new_salary = float(input("Taper le nouveau salaire = "))
                update_salary(employee_id, new_salary)
            case "7":
                display_top_department()
            case "0":
                print("Quitter le programme")
                save_entreprise_data()
                break
            case _:
                print("Votre choix pas existe, les choix disponibles: (0-7) ")

main()     #appeler la fonction main
search_employee('DF245900')
display_top_department()
