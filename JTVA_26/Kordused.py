import random
#1. ül kirjuta programm, mis kuvab kasutaja sisestatud arvu n (1–9) järgi ekraanile n jänest kõrvuti. Kahe jänese vahel on üks tühikuveerg, see võib olla ka pärast viimast jänest. Kopeeri jänese kuju näitest arenduskeskkonda.


n = int(input("Sisesta arv mitu jänest tahad (1-9): "))

print("(\\_/) " * n)

print("(o o) " * n)

print("/ | \\* " * n)

#2. ül arvuta arvude summa vahemikus 0 kuni L (kaasa arvatud).    Näide: 0 + 1 + 2 + 3 + … + 14.

L = int(input("Sisesta arv L: ")) #int teeb teksti täisarvuks

summa = 0 # loob muutuja, alguses pole midagi liidetud, mis tähendab ,et see on 0

for i in range(L + 1): # muutuja i saab järjest väärtused 0,1,2 kuni L

    summa += i # liidab praeguse i summale

print("Summa on", summa)

#3. ül programm genereerib juhusliku täisarvu vahemikus 0–100. Kasutaja peab selle ära arvama kuni 10 katsega. Pärast iga vale katset ütleb programm, kas otsitav arv on suurem või väiksem. Kui kasutaja 10 katsega ära ei arva, kuvatakse õige vastus.
arv = random.randint(0, 100) # võtab juhusliku arvu vahemikus 0 kuni 100

for katse in range(1, 11): # katse 1 kuni 10 # for tsükkel annab 10 katsett

    pakkumine = int(input(f"Katse {katse}/10. Paku arv: ")) # pakud arve


    if pakkumine == arv: #kontrollib kas pakkumine õige

        print("Õige! Arvasid ära!")

        break #lõpetab tsükli

    elif pakkumine < arv: #kui arv on väiksem siis ütleb et suurem ning kui arv on väiksem siis ütleb et väiksem

        print("Vale! Otsitav arv on suurem.")

    else:

        print("Vale! Otsitav arv on väiksem.")

else:

    print("Kahjuks ei arvanud ära. Õige vastus oli", arv) # kui katsed tehtud ütleb ,et ei arvanud ära ning näitab õiget vastust

#4. ül programm genereerib juhusliku täisarvu vahemikus 0–100. Kasutaja peab selle ära arvama kuni 10 katsega. Pärast iga vale katset ütleb programm, kas otsitav arv on suurem või väiksem. Kui kasutaja 10 katsega ära ei arva, kuvatakse õige vastus.

arv = int(input("Sisesta arv: ")) # sisestad arvu

pooratudarv = 0 # muutuja 

while arv > 0: # kui arv on suurem kui 0, siis jätkab tsükkel

    number = arv % 10 #viimane number arvust

    pooratudarv = pooratudarv * 10 + number #lisab selle uue arvu lõppu

    arv = arv // 10 # jagab arvu 10ga

print("Pööratud arv on:", pooratudarv) #väljastab pööratud arvu

#5 ül.  Leia sisestatud täisarvu numbrite summa ja korrutis. Näide: 325 → summa = 10 (3 + 2 + 5), korrutis = 30 (3 × 2 × 5).

arv = int(input("Sisesta täisarv: ")) # küsib arvu, kui see on väiksem kui 0 annab teada et on vale ning küsib uuesti.
while arv < 0:

    print("Miinusega täisarvu ei saa panna.")

    arv = int(input("Sisesta täisarv: "))

summa = 0

korrutis = 1
                        #algväärtused, ehk summa algab 0 ja korrutis 1, need ei muuda esimest tehet. arv 0 ainus number on 0 ehk selle korrutis ka 0
if arv == 0:

    korrutis = 0

while arv > 0: # iga ringiga võetakse viimane number ning liidetakse summale, korrutatakse korrutisega ning eemaldatakse arvust.

    number = arv % 10 # võtab arvu viimase numbri

    summa += number # liidab selle numbri summale

    korrutis *= number # korrutab selle numbri korrutisega
    
    arv //= 10 #täisarvu jagamine

print("Summa =", summa)

print("Korrutis =", korrutis) # 

