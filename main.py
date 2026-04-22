from fltk import *
from math import *
from random import *
from copy import *


def mode_de_jeu():
    efface("effaçable")
    image(taille_fenetre/2, taille_fenetre/2, "fond.png", taille_fenetre, taille_fenetre, "center")
    ligne(taille_fenetre/2, 0, taille_fenetre/2, taille_fenetre, "black", 2, "effaçable")
    texte(taille_fenetre/4, taille_fenetre/2, "Contre l'ordinateur", "black", "center", tag="effaçable")
    texte(taille_fenetre/4*3, taille_fenetre/2, "Avec un ami", "black", "center", tag="effaçable")
    mise_a_jour()
    x, y = récupére()
    if x < taille_fenetre/2:
        return 0
    return 1

def difficulté():
    efface("effaçable")
    ligne(taille_fenetre/2, 0, taille_fenetre/2, taille_fenetre, "black", 2, "effaçable")
    texte(taille_fenetre/4, taille_fenetre/2, "Facile", "black", "center", tag="effaçable")
    texte(taille_fenetre/4*3, taille_fenetre/2, "Normal", "black", "center", tag="effaçable")
    mise_a_jour()
    x, y = récupére()
    if x < taille_fenetre/3:
        return 0
    return 1


def terrain():
    efface("effaçable")
    ligne(0, taille_fenetre/4, taille_fenetre, taille_fenetre/4, "black", 2)
    texte(taille_fenetre/4, taille_fenetre/8, "Équipe 1 : (X)", "black", "n")
    texte(3*taille_fenetre/4, taille_fenetre/8, "Équipe 2 : (O)", "black", "n")
    for i in range(2):
        ligne((i*2+3)*taille_fenetre/8, taille_fenetre/4, (i*2+3)*taille_fenetre/8, taille_fenetre, "black", 2)
        ligne(taille_fenetre/8, (i+2)*taille_fenetre/4, 7*taille_fenetre/8, (i+2)*taille_fenetre/4, "black", 2)
    mise_a_jour()

def grille():
    lst = []
    for i in range(3):
        lst.append([""]*3)
    return lst

def récupére():
    while True:
        ev = attend_ev()
        ty = type_ev(ev)
        if ty == 'ClicGauche':
            x, y = abscisse(ev), ordonnee(ev)
            return x, y
        elif ty == 'Quitte':  
            exit()

def jeu():
    while True:
        x, y = récupére()
        if taille_fenetre/8 < x < 7*taille_fenetre/8 and taille_fenetre/4 < y < taille_fenetre:
            if x < 3*taille_fenetre/8:
                col = 0
            elif x < 5*taille_fenetre/8:
                col = 1
            else:
                col = 2

            if y < taille_fenetre/2:
                lig = 0
            elif y < 3*taille_fenetre/4:
                lig = 1
            else:
                lig = 2
            
            if lst_grille[lig][col] == "":
                texte(taille_fenetre/4 *(1 + col), taille_fenetre/4 *(3/2 + lig), lst_joueur[joueur_actuel], "black", "center", tag="effaçable")
                mise_a_jour()
                lst_grille[lig][col] = lst_joueur[joueur_actuel]
                break
        elif taille_fenetre/8*3 < x < taille_fenetre/8*5 and 0 < y < taille_fenetre/8:
            return True 
             
def cases_vides(lst):
    liste = []
    for i in range (len(lst)):
        for j in range (len(lst)):
            if lst[i][j] == "":
                liste.append((i,j))
    return liste
            
def gagne(lst, joueur_actuel):
    if lst_joueur[joueur_actuel] == lst[0][0] == lst[1][1] == lst[2][2]:
        return False
    if lst_joueur[joueur_actuel] == lst[0][2] == lst[1][1] == lst[2][0]:
        return False
    for i in range (len(lst)):
        if lst_joueur[joueur_actuel] == lst[0][i] == lst[1][i] == lst[2][i] or lst_joueur[joueur_actuel] == lst[i][0] == lst[i][1] == lst[i][2]:
            return False
    return True 

def bot_facile(lst):
    return choice(cases_vides(lst))

def gagner_bloquer(jr, n, lst):
    c_v = cases_vides(lst)
    new_lst = deepcopy(lst)
    for i, j in c_v:
        new_lst[i][j] = jr
        if not gagne(new_lst, n):
            lst[i][j] = "X"
            return i, j 
        new_lst[i][j] = ""
    
def bot_normal(lst):
    test = gagner_bloquer("X", 1, lst)
    if test :
        return test[0], test[1]
    
    test = gagner_bloquer("O", 0, lst)
    if test :
        return test[0], test[1]
        
    if lst[1][1] == "":
        return 1, 1
    
    lst_coin = [(0, 0), (0, 2), (2, 0), (0, 0)]
    lst_libre = []
    for i, j in lst_coin:
        if lst[i][j] == "":
            lst_libre.append((i, j))
    if lst_libre:
        return choice(lst_libre)
    
    return bot_facile(lst)
    
def bot(lst, n):
    if n == 0:
        i, j = bot_facile(lst)
    else:
        i, j = bot_normal(lst)
    lst[i][j] = "X"
    texte(taille_fenetre/4 *(1 + j), taille_fenetre/4 *(3/2 + i), lst_joueur[joueur_actuel], "black", "center", tag="effaçable")
    mise_a_jour()

def affichage_score(X, O):
    texte(taille_fenetre/4, taille_fenetre/16*3, str(X), "black", "n", tag="effaçable")
    texte(3*taille_fenetre/4, taille_fenetre/16*3, str(O), "black", "n", tag="effaçable")
    rectangle(taille_fenetre/8*3, 0, taille_fenetre/8*5, taille_fenetre/8, "black", epaisseur=2, tag="eff")
    texte(taille_fenetre/2, taille_fenetre/16, "Menu", "black", "center", tag="eff")

def fin_partie(joueur_actuel, X, O):
    if not gagne(lst_grille, joueur_actuel):
        if joueur_actuel == 0:
            O += 1
        else:
            X += 1
    return X, O

if __name__ == '__main__':
    taille_fenetre = 600
    cree_fenetre(taille_fenetre, taille_fenetre)
    while True:
        joueur_actuel = 0
        lst_joueur = ["O", "X"]
        O = 0
        X = 0

        nb_joueur = mode_de_jeu()

        diff = difficulté() if nb_joueur == 0 else None
        terrain()

        test = False

        while True:
            affichage_score(X, O)
            lst_grille = grille()

            while gagne(lst_grille, joueur_actuel) and cases_vides(lst_grille):
                joueur_actuel = (joueur_actuel + 1) % 2

                if nb_joueur == 0:
                    if joueur_actuel == 0:
                        test = jeu()
                        if test:
                            break
                    else:
                        bot(lst_grille, diff)
                else:
                    test = jeu()
                    if test:
                        break

            if test:
                break

            X, O = fin_partie(joueur_actuel, X, O)

            efface("eff")
            texte(taille_fenetre/2, taille_fenetre/16, "Cliquez pour relancer une partie", "black", "center", tag="effaçable")

            joueur_actuel = (joueur_actuel + 1) % 2
            attente(1)
            attend_ev()
            efface("effaçable")