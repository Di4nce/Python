# a) Skriv en funksjon som tar inn masse i kg og fart i meter pr. sekund som parametere.
# Funksjonen skal regne ut og returnere kinetisk energi. Formelen for kinetisk energi E er:
# E = (1/2)*masse*fart*fart (3%) 
# 
# b) Skriv et Python script som leser inn masse og fart fra brukeren, bruker funksjonen fra
# deloppgave a) til å regne ut kinetisk energi, og skriver ut dette. (3%) 
# Skriv svaret ditt her. Endringer blir lagret automatisk.
def kinetisk(masse, fart):
    energi = (1/2)*masse*fart*fart
    return energi

masse = float(input("Skriv inn masse i kg: "))
fart = float(input("Skriv inn fart i meter pr. sekund: "))

kinetisk_energi = kinetisk(masse, fart)
print(f"Kinetisk energi: {kinetisk_energi}")