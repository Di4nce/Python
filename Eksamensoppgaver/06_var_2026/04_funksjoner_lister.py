# Skriv en funksjon som tar inn to lister, kall dem liste1 og liste2. De to listene kan være ulikt lange. Funksjonen skal lage og returnere ei ny liste hvor hvert element i den nye lista er lik elementet på
# samme plass (indeks) i liste1 hvis elementet på samme plass (indeks) i liste2 er over 0, ellers skal
# elementet være 0. Den nye lista skal ha lengde lik den korteste av de to listene som kommer inn.
# (4%)

# Eksempel: hvis liste1 er [6, 3, -1, 4, 2, 4] og liste2 er [1, 3, -1, -1, 3, 2, -1, 6, 5] så skal funksjonen
# returnere lista [6, 3, 0, 0, 2, 4]. 

# Lag et eksempel-script hvor du kaller funksjonen med to lister og skriver ut resultatet. (2%)
# Skriv svaret ditt her. Endringer blir lagret automatisk.

def funksjon(liste1, liste2):
    liste3 = []
    for i in range(min(len(liste1), len(liste2))):
        if liste2[i] > 0:
            liste3.append(liste1[i])
        else:
            liste3.append(0)
    return liste3

liste_1 = [6, 3, -1, 4, 2, 4]
liste_2 = [1, 3, -1, -1, 3, 2, -1, 6, 5]
liste_4 = funksjon(liste_1, liste_2)
print(liste_4)