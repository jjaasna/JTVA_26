#1. ül, Sisestatakse 15 arvu. Leia, mitu neist on täisarvud.
#taisarvude_summa = 0
#for i in range(15):
   # arv = float(input("Sisesta arv: " + str(i + 1) + ": "))
  #  if arv.is_integer(): 
 #       taisarvude_summa += 1
#print("Täisarve oli: ", taisarvude_summa)

#2. ül, Küsi kasutajalt arv A. Leia kõigi naturaalarvude summa vahemikus 1 kuni A.
while True:
    try:
        A = int(input("Sisesta naturaalarv A: "))
        break
    except ValueError:
        print("Palun sisesta kehtiv arv.")
summa = 0
arv = 1
while arv<=A: #while tingimus
    summa += arv
    arv += 1
print(f"summa on {summa}.") 

#3. ül, Sisestatakse 8 arvu. Leia nende korrutis (ainult positiivsete arvude puhul).
korrutis = 1
#tsükkel küsib 8 arvu
for i in range(8):
    #sisestad arvu.
    arv = float(input("Sisesta arv " + str(i + 1) + ": "))
    #korrutab ainult positiivsed arvud
    if arv > 0:
        korrutis *= arv 
print("Positiivsete arvude korrutis:", korrutis)


#4. ül, Koosta programm, mis väljastab ekraanile arvude ruudud vahemikus 10 kuni 20.
for i in range(10, 21):  # Tsükkel käib läbi arvud 10 kuni 20
    print(i, "ruut on", i**2) # Väljastab arvu ja selle ruudu i**2 tähendab i astmes 2


#17. ül,Kirjuta programm, mis väljastab kasutaja valitud arvu korrutustabeli järgmisel kujul:
arv = int(input("Sisesta arv: ")) 

    
while True: # Küsime arvu seni, kuni kasutaja sisestab korrektse täisarvu
    try:
        arv = int(input("Sisesta arv: ")) #Küsib arvu ning int teiseldab täisarvuks
        # Kui teisendus õnnestus, väljume tsüklist
        break
    except ValueError:
        # Teisendus ebaõnnestus, küsime uuesti
        print("Vigane sisend! Palun sisesta täisarv.")

# Tsükkel käib läbi arvud 1 kuni 9
for i in range(1, 10):
    # Väljastame rea kujul "arv*i=tulemus"
    print(f"{arv}*{i}={arv * i}") #koostab reakujul ,ex: 2*1=2