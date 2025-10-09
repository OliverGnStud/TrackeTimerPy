
import csv
from datetime import datetime, timedelta

#Fagene mine i array

FAG = ["Imat", "Matte 1", "Ing prosjekt", "TTT","INGT"]

Filnavn  = "studielogg.csv"

UKE_MAL_TIMER = 40  #Ukentlig mål

def meny():
    print("\n Velg fag")
    for i, fag in enumerate(FAG, 1):
        print(f"{i}. {fag}")
    print(f"{len(FAG) + 1}. Vis statistikk")
    print(f"{len(FAG) + 2}. Vis ukentlig progresjon")
    print(" 0. Avslutt")

def hent_valg():
    #henter og valid valget
    while True:
        try: 
            valg = int(input("\nSkriv inn faget:"))
            if 0 <= valg <= len(FAG) + 2:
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

def totTidperFag(fag):
    #Beregner totalt antall minutter brukt på fag
    try:
        totalt = 0
        with open(Filnavn, 'r', encoding='utf-8') as fil:
            reader = csv.DictReader(fil)
            for rad in reader:
                if rad['Fag'] == fag:
                    totalt += int(rad['Minutter'])
        timer = totalt // 60            # 
        minutter = totalt % 60 

        print(f"\nTotal tid brukt på {fag}: {timer} timer og {minutter} minutter ({totalt} minutter)")
        return totalt
    except FileNotFoundError:
        print(f"Finner ikke file {Filnavn}. Ingen data er logget enda")
        return 0
    except (KeyError, ValueError) as e:
        print(f"Feil ved lesing av data: {e}")
        return 0
    

def vis_ukentlig_progresjon():
    try: 
        #Finn dagens dato og start av uken
        idag = datetime.now()
        ukedag = idag.weekday() # 0 = mandag, 6 = søndag
        start_uke = idag - timedelta(days=ukedag)
        start_uke_str = start_uke.strftime("%Y-%m-%d")

        total_denne_uken = 0

        with open(Filnavn, 'r', encoding='utf-8') as fil:
            reader = csv.DictReader(fil)
            for rad in reader:
                dato_str = rad['Dato']
                if dato_str >= start_uke_str:
                 total_denne_uken += int(rad['Minutter'])
        
        timer = total_denne_uken / 60
        mal_minutter = UKE_MAL_TIMER * 60
        prosent = (total_denne_uken/mal_minutter) * 100

        print("\n" + "-"*50)
        print(f"Ukentlig progresjon (Uke {start_uke.isocalendar()[1]})")
        print("\n" + "-"*50)
        print(f"Ukens mål: {UKE_MAL_TIMER} timer")
        print(f"Jobbet hittil {timer:.1f} timer ({total_denne_uken} min)")
        print(f"Progresjon: {prosent:.1f}")

        #Lage en dynamisk progresjons bar (fancy)

        antall_bokser = 20
        fulle_bokser = int((prosent / 100) * antall_bokser)
        tomme_bokser = antall_bokser - fulle_bokser

        progressbar = "█" * fulle_bokser + "░" * tomme_bokser
        print(f"[{progressbar}]")

        gjenstar = (mal_minutter - total_denne_uken) / 60
        if gjenstar > 0:
            print(f"\nDu må jobbe {gjenstar:.1f} timer til denne uken")
        else:
            print(f"\nGOOD WORK OLIVER")
        print("-"*50)
        return total_denne_uken
    except FileNotFoundError:
        print(f"Finner ikke filen {Filnavn}. Ingen data er logget enda")
        return 0
    except (KeyError, ValueError) as e:
        print(f"Feil ved lesing av data: {e}")
        return 0

def main():
    print("Studieloggføring")

    while True:
        meny()
        valg = hent_valg()

        if valg == 0:
            print("\nGOOD WORK")
            break
        elif valg == len(FAG) + 1:
            print("\n===Statistikk===")
            for fag in FAG:
                totTidperFag(fag)
            continue
        elif valg == len(FAG) + 2:
            vis_ukentlig_progresjon()
            continue
        fag = FAG[valg - 1]
        minutter = hent_tid_brukt()
        loggfor(fag, minutter)
if __name__ == "__main__":
    main()
