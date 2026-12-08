#1. ül, Sisestatakse 15 arvu. Leia, mitu neist on täisarvud.
taisarvude_summa = 0
for i in range(15):
    arv = float(input("Sisesta arv: " + str(i + 1) + ": "))
    if arv.is_integer():
        taisarvude_summa += 1
print("Täisarve oli: ", taisarvude_summa)

#2. ül, Küsi kasutajalt arv A. Leia kõigi naturaalarvude summa vahemikus 1 kuni A.
A = int(input("Sisesta naturaalarv A: "))
summa = 0
arv = 1
if arv >=1:
    while arv<=A: #while tingimus
        summa += arv
        arv += 1
    print(f"summa on {summa}.")
else:
    print("Palun sisesta arv mis on 1 või suurem.")

#3. ül, Sisestatakse 8 arvu. Leia nende korrutis (ainult positiivsete arvude puhul).
korrutis = 1
for i in range(8):
    arv = float(input("Sisesta arv " + str(i + 1) + ": "))
    if arv > 0:
        korrutis *= arv
print("Positiivsete arvude korrutis:", korrutis)


#4. ül, Koosta programm, mis väljastab ekraanile arvude ruudud vahemikus 10 kuni 20.
for i in range(10, 21):
    print(i, "ruut on", i**2)

#17. ül,Kirjuta programm, mis väljastab kasutaja valitud arvu korrutustabeli järgmisel kujul:
arv = int(input("Sisesta arv: ")) #Küsib arvu ning int teiseldab täisarvuks

for i in range (1, 10): #arvud 1-9
    print(f"{arv}*{i}={arv * i}") #koostab reakujul ,ex: 2*1=2