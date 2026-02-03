students = [
    ("Ali" , 12),
    ("Fatou" , 17),
    ("Moussa" , 9),
    ("Awa" , 14),
    ("Ibrahima" , 7),
]
print ("nom et note des etudiants :")
for name, grade in students:
    print(f"Nom: {name}, Note: {grade}")

moy = 0
som = 0
som =+grade
moy = som / len(students)
print("la moyenne de la classe est:" , moy)

noteMax = 0
noteMin = 0
for name, grade in students:
    if(grade > noteMax):
        noteMax = grade 
print ("la note maximale est :" , noteMax)

for name, grade in students:
    if(grade> 0 and grade < 9):
        noteMin = grade 
print ("la note minimale est :" , noteMin)

EtudiantAdmis = 0
for name, grade in students:
    if(grade >= 10):
        EtudiantAdmis = EtudiantAdmis + 1
print ("la liste des etudiants admis est :" , EtudiantAdmis)

EtudiantAjournes = 0
for name, grade in students:
    if(grade <= 10):
        EtudiantAjournes = EtudiantAjournes + 1
print ("la liste des etudiants ajournes est :" , EtudiantAjournes)

studentsnew = [
    ("Ali" , 12),
    ("Fatou" , 17),
    ("Awa" , 14),
]

print ("nom et note des etudiants admis :")
for name, grade in studentsnew:
    print(f"Nom: {name}, Note: {grade}")







