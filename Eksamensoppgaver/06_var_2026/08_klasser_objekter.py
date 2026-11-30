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