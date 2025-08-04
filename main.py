#Reverse "BONJOUR TOTO"

import random
import time


def reverseStringBoucle(maChaine):
    print(maChaine)
    maNouvelleChaine=""
    for c in maChaine:
        maNouvelleChaine = c + maNouvelleChaine
    print(maNouvelleChaine)

reverseStringBoucle("BONJOUR TOTO")  

def reverseStringSlice(maChaine):
    print(maChaine)
    maNouvelleChaine=maChaine[::-1]
    print(maNouvelleChaine)

reverseStringSlice("BONJOUR TITI")  

#Mot le plus court et le plus long dans une phrase
s = "Une souris verte qui courait dans l'herbe, je l'attrape par la queue, je la montre à ces messieurs, ces messiers me disent trempez-là dans l'huile, trempez-là dans l'eau, ça fera un escargot tout chaud."
def gest_min_and_max_word(sentence):
    modified_sentence = ''.join(char for char in sentence if not(char == '.' or char == ','))
    #print(modified_sentence) 
    list_word = modified_sentence.split(" ")
    minWord = min(list_word, key=len)
    maxWord = max(list_word, key=len)
    #print(minWord)  
    #print(maxWord)  
    return (minWord, maxWord)

minWord, maxWord = gest_min_and_max_word(s)
print("Le mot le plus petit est :", minWord)
print("Le mot le plus grand est :", maxWord) 

#Mot le plus court et le plus long dans une phrase par ordre alphabétique
s = "Un chasseur sachant chasser sans son chien, ça se chasse aussi, sachez-le!"
def gest_min_and_max_word_ordre_alphabetique(sentence):
    modified_sentence = ''.join(char for char in sentence if not(char == '.' or char == ','))

    list_word = modified_sentence.split(" ") 
    list_word.sort()   
    minWord = min(list_word, key=len)
    maxWord = max(list_word, key=len)
    """ #OU BIEN
    list_word = modified_sentence.split(" ")   
    minWord, maxWord = gest_min_and_max_word(sentence)
    list_word.sort()
    all_max_words = ([w for w in list_word if len(w) == len(maxWord) ])
    all_min_words = ([w for w in list_word if len(w) == len(minWord) ])
    """
    return (minWord, maxWord)

minWord, maxWord = gest_min_and_max_word_ordre_alphabetique(s)
print("Le mot le plus petit est :", minWord)
print("Le mot le plus grand est :", maxWord) 

#ALGO FONDAMENTAL TRIS
#Du plus petit au plus grands : selection n^2 / bulles n^2 / rapide nlogn : plus efficace
# generate_random_list(n, min, max)  3, 0, 10  [7, 10, 5]
# selection_sort(l)

def generate_random_list(n, min, max):
    l = []
    for i in range(n):
        e = random.randint(min, max)
        l.append(e)
    return l

def selection_sort(l):
    debut = time.time()  # Temps de début
    for unsorted_index in range(0, len(l)-1):
        min = l[unsorted_index]
        min_index = unsorted_index
        for i in range(unsorted_index+1, len(l)):
            if l[i] < min:
                min = l[i]
                min_index = i          #   V            m
        l[min_index] = l[unsorted_index]   #  [5, 8, 10, 2, 5]
        l[unsorted_index] = min            #  [1, 8, 10, 2, 5]
    fin = time.time()  # Temps de fin
    duree = fin - debut
    print()
    print(f"Temps de tri selection: {duree:.6f} secondes")
    print()
    return l

print()
print()
print("************TRI SELECTION***********")
l = generate_random_list(300, -2000, 2000)
print("UNSORTED:", l)
selection_sort(l)
print("SORTED:  ", l)

def tri_a_bulles(liste):
    debut = time.time()  # Temps de début
    n = len(liste)
    for i in range(n):
        # On va jusqu'à n-i-1 car les derniers éléments sont déjà triés
        for j in range(0, n - i - 1):
            if liste[j] > liste[j + 1]:
                # Échanger les éléments s'ils ne sont pas dans le bon ordre
                liste[j], liste[j + 1] = liste[j + 1], liste[j]
    fin = time.time()  # Temps de fin
    duree = fin - debut
    print()
    print(f"Temps de tri Bulles: {duree:.6f} secondes")
    print()
    return liste

print()
print()
print("************TRI BULLES***********")
liste = generate_random_list(300, -2000, 2000)
print("UNSORTED:", liste)
tri_a_bulles(liste)
print("SORTED:  ", liste)

def tri_rapide(liste):#Quick Sort
    debut = time.time()

    def quick_sort(tab):
        if len(tab) <= 1:
            return tab
        else:
            pivot = tab[0]
            gauche = [x for x in tab[1:] if x <= pivot]
            droite = [x for x in tab[1:] if x > pivot]
            return quick_sort(gauche) + [pivot] + quick_sort(droite)

    resultat = quick_sort(liste)

    fin = time.time()
    duree = fin - debut
    print()
    print(f"Temps de tri rapide : {duree:.6f} secondes")
    print()
    return resultat

print()
print()
print("************TRI RAPIDE***********")
liste = generate_random_list(300, -2000, 2000)
print("UNSORTED:", liste)
tri_rapide(liste)
print("SORTED:  ", liste)


def tri_radix(liste):#TimSort
    debut = time.time()
    if not liste:
        return liste

    # Trouver le nombre maximal pour connaître le nombre de chiffres
    max_val = max(liste)
    exp = 1  # Exposant pour isoler chaque chiffre (unités, dizaines, etc.)

    while max_val // exp > 0:
        # Appliquer le tri par base 10 pour chaque chiffre
        liste = tri_comptage_par_chiffre(liste, exp)
        exp *= 10

    fin = time.time()
    duree = fin - debut
    print()
    print(f"Temps de tri rapide : {duree:.6f} secondes")
    print()

    return liste

def tri_comptage_par_chiffre(liste, exp):
    n = len(liste)
    sortie = [0] * n
    compte = [0] * 10  # Chiffres de 0 à 9

    # Compter les occurrences de chaque chiffre
    for nombre in liste:
        index = (nombre // exp) % 10
        compte[index] += 1

    # Transformer le compte en positions cumulées
    for i in range(1, 10):
        compte[i] += compte[i - 1]

    # Construire la sortie (à l'envers pour garder la stabilité)
    for i in range(n - 1, -1, -1):
        index = (liste[i] // exp) % 10
        sortie[compte[index] - 1] = liste[i]
        compte[index] -= 1
    return sortie

print()
print()
print("************TRI RADIX***********")
liste = generate_random_list(300, -2000, 2000)
print("UNSORTED:", liste)
tri_radix(liste)
print("SORTED:  ", liste)

input()#cas  installer main.py => exe => permet de sortir avec un enter sinon, va trop vite !