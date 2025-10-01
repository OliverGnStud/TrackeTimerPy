
import csv
from datetime import datetime

#Fagene mine i array

FAG = ["Imat", "Matte 1", "Ing prosjekt", "TTT","INGT"]

Filnavn  = "studielogg.csv"

def meny():
    print("\n Velg fag")
    for i, fag in enumerate(FAG, 1):
        print(f"{i}. {fag}")
    print(" 0. Avslutt")

def hent_valg():
    #henter og valid valget
    while True:
        try: 
            valg = int(input("\nSkriv inn faget:"))
            if 0 <= valg <= len(FAG):
                return valg
            else:
                print("Ugyldig")
        except ValueError:
            print("Skriv inn et tall pls")

def hent_tid_brukt():
    while True:
        try:
            minutter = int(input("Hvor mange mins har du jobba?"))
            if minutter > 0:
                return minutter
            else:
                print("Antall mins må være positiv")
        except ValueError:
            print("Vennligst skriv et gyldig tall int")

def loggfor(fag, minutter):
    #lagerer økta i csv-fila
    try: 
        # 'a+' betyr at vi legger til på slutten av filen, og oppretter filen hvis den ikke finnes
        with open(Filnavn, 'a+', newline='', encoding='utf-8') as fil:
            fil.seek(0) #Går til starten av filen for å sjekke om den er tom
            er_tom = fil.read(1) == ''

            writer = csv.writer(fil)

            #Lage filnavn hvis fil e ny

            if er_tom:
                writer.writerow(["Dato","Klokkeslett","Fag","Minutter"])

            #Hent dato og klokkeslett med biblotek
            now = datetime.now()
            dato = now.strftime("%Y-%m-%d")
            klokkeslett = now.strftime("%H:%M:%S")

            #Skriv ny økt til filen
            writer.writerow([dato, klokkeslett, fag, minutter])
            print(f"\n Loggført: {minutter} minutter på {fag}")

    except IOError:
        print(f"Feil oppstod under making av filen {Filnavn}")

def main():
    print("Studieloggføring")

    while True:
        meny()
        valg = hent_valg()

        if valg == 0:
            print("\nGOOD WORK")
            break

        fag = FAG[valg - 1]
        minutter = hent_tid_brukt()

        loggfor(fag, minutter)
if __name__ == "__main__":
    main()
