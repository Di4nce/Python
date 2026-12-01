# Gitt følgende tekstfil, som du kan anta heter "hastigheter.txt" og at den ligger i samme mappe som
# Python-scriptet ditt: 

# tid (sek);hastighet (m/s)
# 2;3,4
# 4;2,3
# 6;5,5
# 8;2,4
# 10;10,1 

# Merk at linja "tid (sek);hastighet (m/s)" er med som første linje i fila
# Gitt følgende script som er et forsøk på å lese denne fila og skrive ut innholdet: 

# tider = list()
# hastigheter = list()
# with open("hastigheter.txt", encoding="UTF8") as fila:
#     for linje in fila:
#         komponenter = linje.split(",")
#         tider.append(int(komponenter[0]))
#         hastigheter.append(int(komponenter[1]))
# print(tider)
# print(hastigheter) 

# a) Forklar hva som er feil i denne koden og fiks feilene du finner (5%)
# b) Legg inn kode som håndterer feilformaterte linjer i fila ved å hoppe over den feilformaterte linja.
# (3%)
# c) Lag kode som lager to plott: et plott med tid på x-aksen og hastighet på y-aksen, og et plott med
# tid på x-aksen og kinetisk energi på y-aksen. Du kan anta at du har en funksjon kinetisk_energi
# som tar inn masse og fart og regner ut kinetisk energi, kanskje fra oppgave 3, "Enkel Funksjon".
# Bruk verdien 10 for masse og verdier fra fila for fart. (4%) 
# Skriv svaret ditt her. Endringer blir lagret automatisk.
import matplotlib.pyplot as plt

tider = list()
hastigheter = list()
energier = list()
with open("hastigheter.txt", mode="r", encoding="UTF8") as filen:
    filen.readline() # Hopper over første linjen siden vi ikke trenger dette
    linje_nr = 1
    for linje in filen:
        linje_nr += 1
        try:
            komponenter = linje.split(";") # Vi må splitte på ;
            hastighet = komponenter[1].replace(",", ".") # Må få gjort om fra norsk ,
            energi = kinetisk_energi(10, hastighet)
            energier.append(float(energi))
            tider.append(int(komponenter[0]))
            hastigheter.append(float(hastighet)) # Må være float siden vi har desimal
        except (ValueError, TypeError, IndexError):
            print(f"Feilformatert i linje {linje_nr}, hoppet over")
print(tider)
print(hastigheter)

plt.subplot(1, 2, 1)
plt.plot(tider, hastigheter)
plt.subplot(1, 2, 2)
plt.plot(tider, energier)
plt.show()