def mention(note):
    if note >= 16: 
        return "Très bien"
    elif note >= 14: 
        return "Bien"
    elif note >= 12: 
        return "Assez bien"
    elif note >= 10: 
        return "Passable"
    else:
        return "Non admis"
def moyenne(nombres_list):
    return sum(nombres_list) / len(nombres_list)
def afficher_bulletin(notes):
    print("Bulletin de notes :")
    for i, note in enumerate(notes):
        print(f"Note n°{i + 1} : {note} - Mention : {mention(note)}")
    print(f"La moyenne des notes est : {moyenne(notes)}")
    print(f"La note la plus basse est : {min(notes)}")
    print(f"La note la plus haute est : {max(notes)}")
    afficher_bulletin([12, 15.5, 8, 17])