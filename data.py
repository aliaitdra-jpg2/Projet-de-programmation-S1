entreprise=[]

import os

entreprise=[]

def charger_entreprise():  #fonction pour charger la liste "entreprise" par le contenu de fichier "employe.txt"
     global entreprise
     if not os.path.exists("employe.txt"):
         print("le fichier \"employe.txt\" pas existe. ")
         return
     with open("employe.txt", "r") as f:
         for line in f:
             entreprise_data = line.strip().split(",")
             employee = {
                     "employee_id": entreprise_data[0],
                     "full_name": entreprise_data[1],
                     "department": entreprise_data[2],
                     "position": entreprise_data[3],
                     "salary": float(entreprise_data[4])
                 }
             entreprise.append(employee)

def save_entreprise_data():  #fonction pour sauvegarder les changements sur la liste "entreprise" dans la fichier "employe.txt"
    global entreprise
    with open("employe.txt", "w") as f:
        for employee in entreprise:
            line = f"{employee["employee_id"]},{employee["full_name"]},{employee["department"]},{employee["position"]},{employee["salary"]}\n"
            f.write(line)             