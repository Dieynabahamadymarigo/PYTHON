# SUJET 1 — Gestion des projets étudiants

# --- Classe Formation ---
class Formation:
    def __init__(self, numero, nom, promotion):
        self.__numero = numero
        self.__nom = nom
        self.__promotion = promotion

    @property
    def nom(self):
        return self.__nom

    def __str__(self):
        return f"Formation {self.__nom} ({self.__promotion})"


# --- Classe Etudiant ---
class Etudiant:
    def __init__(self, numero, nom, prenom, formation):
        self.__numero = numero
        self.__nom = nom
        self.__prenom = prenom
        self.__formation = formation  

    @property
    def nom(self):
        return self.__nom

    def __str__(self):
        return f"Etudiant : {self.__prenom} {self.__nom}"


# --- Classe Projet ---
class Projet:
    def __init__(self, numero, nom_matiere, sujet, date_prevue):
        self.__numero = numero
        self.__nom_matiere = nom_matiere
        self.__sujet = sujet
        self.__date_prevue = date_prevue

    def __str__(self):
        return f"Projet : {self.__nom_matiere} - {self.__sujet}"


# --- Classe Binome ---
class Binome:
    def __init__(self, numero, etudiant1, etudiant2, projet):
        self.__numero = numero
        self.__etudiant1 = etudiant1
        self.__etudiant2 = etudiant2
        self.__projet = projet
        self.__note_rapport = None      
        self.__date_remise = None

    def set_note_rapport(self, note):
        self.__note_rapport = note

    def __str__(self):
        return f"Binome {self.__numero} - Projet : {self.__projet}"


# --- Classe NoteIndividuelle ---
class NoteIndividuelle:
    def __init__(self, etudiant, binome, note_soutenance):
        self.__etudiant = etudiant
        self.__binome = binome
        self.__note_soutenance = note_soutenance

    def calculer_note_finale(self, note_rapport, points_retard):
        # La note finale = moyenne rapport+soutenance - points de retard
        moyenne = (note_rapport + self.__note_soutenance) / 2
        return max(0, moyenne - points_retard)  # ne peut pas être négative

    def __str__(self):
        return f"Note soutenance de {self.__etudiant} : {self.__note_soutenance}"


# test 

if __name__ == '__main__':

    # On crée une formation
    formation = Formation(1, "MIAGE-IF", "Initiale")
    print(formation)

    # On crée deux étudiants
    etudiant1 = Etudiant(1, "Diallo", "Amy", formation)
    etudiant2 = Etudiant(2, "Ndiaye", "Mouhamed", formation)
    print(etudiant1)
    print(etudiant2)

    # On crée un projet
    projet = Projet(1, "Base de données", "Gestion de stock", "2026-05-01")
    print(projet)

    # On crée un binôme
    binome = Binome(1, etudiant1, etudiant2, projet)
    binome.set_note_rapport(15)
    print(binome)

    # On crée les notes individuelles
    n1 = NoteIndividuelle(etudiant1, binome, 18)
    n2 = NoteIndividuelle(etudiant2, binome, 13)

    # Affiche la moyenne
    print(n1.calculer_note_finale(14, 2))  
    print(n2.calculer_note_finale(14, 2)) 