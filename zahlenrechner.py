#HexaBibliothek
hexas={
    0:"0",
    1:"1",
    2:"2",
    3:"3",
    4:"4",
    5:"5",
    6:"6",
    7:"7",
    8:"8",
    9:"9",
    10:"A",
    11:"B",
    12:"C",
    13:"D",
    14:"E",
    15:"F"
}




#Umrechner Dezimal in Binär und Hexa-Dezimal

def Dezimal_zu_Binär(zahl):
    eingabe= zahl
    binär = []
    while eingabe !=0:
        binär.append(1 if eingabe%2 else 0)
        eingabe= eingabe//2
    while True:
        if len(binär)<8:
            binär.append(0)
        else:
            print("Ihre Zahl umgerechnet in Binär:",binär[::-1])
            return binär[::-1]
 

def Dezimal_zu_Hexa(zahl):
    eingabe= zahl
    hexa= []
    while eingabe !=0:
        hexa.append(hexas[eingabe % 16])
        eingabe = eingabe //16
    while True:
        if len(hexa)<2:
            hexa.append(0)
        else:
            print("Ihre Zahl umgerechnet in Hexa-Dezimal:", hexa[::-1])
            return hexa[::-1]


#Umrechner Binär und Hexa-Dezimal in Dezimal 
def Binär_zu_Dezimal(zahl):
    eingabe = zahl[::-1]
    Summe = 0
    for i, bit in enumerate(eingabe):
        Summe += int(bit) * 2 ** i
    print("Ihre Zahl umgerechnet in Dezimal:",Summe)
    return Summe

def Hexa_zu_Dezimal(zahl):
    eingabe = zahl[::-1]
    Summe = 0
    hexas_umgedreht= {values : keys for keys, values in hexas.items()}
    for i, hexa in enumerate(eingabe):
        Summe+= hexas_umgedreht[hexa] * 16 ** i
    print("Ihre Zahl umgerechnet in Dezimal:",Summe)
    return Summe

#Ausgabe
while True:
    auswahl= input("Was möchten sie umwandeln? Bitte mit 1-3 antworten: 1 - Dezimal; 2 - Binär; 3- Hexa-Dezimal. Zum Beenden bitte q eingeben\n").lower()

    if auswahl == "1":
        try:
            zahl = int(input("Welche Dezimalzahl soll umgerechnet werden? "))
            Dezimal_zu_Binär(zahl)
            Dezimal_zu_Hexa(zahl)
        except ValueError:
            print("ERROR Bitte richtige Eingabe beachten")
    elif auswahl == "2":
        try:
            zahl = list(input("Welche Binärzahl soll umgerechnet werden? "))
            dezimal = Binär_zu_Dezimal(zahl)
            Dezimal_zu_Hexa(dezimal)
        except ValueError:
           print("ERROR Bitte richtige Eingabe beachten") 
    elif auswahl == "3":
        try:
            zahl = list(input("Welche Hexa-Dezimal soll umgerechnet werden? ").upper())
            dezimal = Hexa_zu_Dezimal(zahl)
            Dezimal_zu_Binär(dezimal)
        except ValueError:
            print("ERROR Bitte richtige Eingabe beachten")
    elif auswahl == "q":
        break
    else:
        print("Bitte eine KORREKTE Auswahl treffen")

    