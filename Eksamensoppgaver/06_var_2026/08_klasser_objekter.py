# Lag en klasse for rom på et universitetscampus. Hvert rom skal ha følgende:
# Et romnavn på formatet «E-342». Formatet skal være en bokstav etterfulgt av en bindestrek
# etterfulgt av tre siffer. Du kan bruke strengmetoden isdigit() for å sjekke om en streng er et
# tall (om strengen kan konverteres til et tall med int() eller float() funksjonene). Du kan bruke
# strengmetoden isalpha() for å sjekke om en streng inneholder bare bokstaver. Begge disse
# returnerer True eller False.
# En kapasitet, som sier hvor mange som kan sitte i rommet.
# En romtype, som er en streng. Eksempler er «Forelesningssal», «øvingsrom», «kontor»,
# «møterom».

# Klassen skal ha:
# 1. En konstruktør som tar inn romnavn, kapasitet og romtype og lagrer dette. (5%)
# 2. En __str__ metode som returnerer en streng på formatet «Romnavn: romtype: kapasitet»
# (4%)
# 3. En setter for romnavn som sjekker at romnavnet er i riktig format og lager en ValueError hvis
# ikke. Konstruktøren skal bruke denne setteren. (5%)

# I tillegg skal du lage:
# 1. Et Python script hvor du lager nye Rom-objekter basert på at brukeren skriver inn romnavn,
# kapasitet og romtype for hvert rom. Sciptet skal avslutte hvis brukeren skriver inn en tom
# streng for romnavn. Rommene skal legges inn i ei liste. (5%)
# 2. En funksjon som søker etter rom basert på romtype og kapasitet. Funksjonen skal ta inn ei
# liste med rom, en romtype og en kapasitet som parametere. Funksjonen skal returnere ei
# liste som skal inneholde rom-objektene for alle rommene som har riktig romtype og
# kapasitet lik eller større enn den som er oppgitt til funksjonen. (5%)

# Skriv svaret ditt her. Endringer blir lagret automatisk.
class Rom:
    def __init__(self, romnavn, kapasitet, romtype):
        self.kapasitet = kapasitet
        self.romtype = romtype
        self.romnavn = romnavn

    def __str__(self):
        return f"Romnavn: {self.romnavn} romtype: {self.romtype} kapasitet: {self.kapasitet}"

    @property
    def romnavn(self):
        return self.__romnavn

    @romnavn.setter
    def romnavn(self, ny_verdi):
        if "-" not in ny_verdi:
            raise ValueError("Mangler bindestrek (-) i romnavn")
        else:
            delt = ny_verdi.split("-")
            bokstav = delt[0]
            tall = delt[1]
            riktig_bokstav = bokstav.isalpha()
            riktig_tall = tall.isdigit()
        if not riktig_bokstav or not riktig_tall or len(bokstav) != 1 or len(tall) != 3:
            raise ValueError("Romnavn skal starte med en bokstav, ha en bindestrek og så et tall")
        else:
            self.__romnavn = ny_verdi

def romsok(romliste, type, kapasitet):
    resultat = []
    for rom in romliste:
        if (rom.romtype == type) and (rom.kapasitet >= kapasitet):
            resultat.append(rom)
    return resultat

if __name__ == "__main__":
    fortsetter = True
    alle_rom = []
    while fortsetter:
        romnavn = input("Skriv inn et romnavn: ")
        if romnavn == "":
            fortsetter = False
            continue
        kapasitet = int(input("Skriv inn kapasitet: "))
        type = input("Skriv inn type rom: ")
        nytt_rom = Rom(romnavn, kapasitet, type)
        alle_rom.append(nytt_rom)

