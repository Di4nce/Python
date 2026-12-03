# Gitt to like lange lister liste1 og liste2. De to er resultat av å lese ei datafil. Hvert element i liste1 er
# et navn på et trafikkmålepunkt. Hvert element i liste2 er antall biler som passerte målepunktet med
# samme indeks (posisjon) i liste1 et gitt døgn. Merk at du ikke vet på forhånd hvilke
# trafikkmålepunkter som er med i liste1 og at liste1 kan ha mange elementer med samme navn. De
# representerer målinger på samme sted men i ulike døgn. 

# Et kort eksempel:
# liste1: ["Ullandhaugveien", "Møllebukta", "Gosen", "Ullandhaugveien", "Møllebukta",
# "Ullandhaugveien"]
# liste2: [9550, 14231, 7023, 10342, 14965, 10056] 

# Merk at dette eksemplet bare viser starten av to mye lengre lister slik at du ser hvordan dataene
# er strukturert. Din kode skal virke også på mye lengre lister enn dette og med andre og kanskje
# flere trafikkmålepunkter enn de tre som er brukt her. 

# Skriv et program som beregner gjennomsnittlig trafikk pr. døgn for alle trafikkmålepunktene i liste1
# og skriver dem ut. I eksempel-listene er trafikkmålepunktet "Ullandhaugveien" med tre ganger i
# liste1, så gjennomsnittet for ullandhaugveien er basert på de tre verdiene med samme indeks i
# liste2: 9550, 10342 and 10056. Gjennomsnittlig trafikk pr. døgn for dette trafikkmålepunktet blir
# derfor (9550+10342+10056)/3 = 9982,67. 

# Hint: Lag to dictionares, begge med navnet på trafikkmålepunktet som nøkkel. Det ene inneholder
# antall forekomster av dette trafikkmålepunktet som verdi og det andre inneholder summen av
# verdiene i liste2 for dette trafikkmålepunktet som verdi. (10%) 

# Eksempelutskrift med listene fra det korte eksemplet:
# Målepunktet Ullandhaugveien har 3 målinger med sum 29948 og gjennomsnitt
# 9982.666666666666
# Målepunktet Møllebukta har 2 målinger med sum 29196 og gjennomsnitt 14598.0
# Målepunktet Gosen har 1 målinger med sum 7023 og gjennomsnitt 7023.0     

# Skriv svaret ditt her. Endringer blir lagret automatisk.
indeks = 0
antall = {}
summen = {}
for sted in liste1:
    if sted not in antall:
        antall[sted] = 1
        summen[sted] = liste2[indeks]
    else:
        antall[sted] += 1
        summen[sted] += liste2[indeks]
    indeks += 1

for sted in summen:
    gjennomsnitt = summen[sted] / antall[sted]
    print(f"Målepunktet {sted} har {antall[sted]} målinger med sum {summen[sted]} og gjennomsnitt {gjennomsnitt}")