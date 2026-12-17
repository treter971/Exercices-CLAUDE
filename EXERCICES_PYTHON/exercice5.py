import random

nombre_mystere = random.randint(1, 100)
essais = 1
nombre_saisie = int(input("Entrez un nombre entre 1 et 100 : "))

while nombre_saisie != nombre_mystere:
    if nombre_saisie > nombre_mystere:
        print("C'est moins")
    else:
        print("C'est plus")
    nombre_saisie = int(input("Entrez un nombre entre 1 et 100 : "))
    essais = essais + 1

print(f"Bravo ! Tu as trouvé en {essais} essais.")