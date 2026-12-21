nombres_notes = input("Nombre de notes ? : ")
nombres_list = []
nombres_notes = int(nombres_notes)

for i in range(nombres_notes):
    note = float(input("Entrez la note n°" + str(i + 1) + " : "))
    nombres_list.append(note)
print(nombres_list)
print(f"La moyenne des notes est : {sum(nombres_list) / len(nombres_list)}")
print(f"La note la plus basse est : {min(nombres_list)}")
print(f"La note la plus haute est : {max(nombres_list)}")