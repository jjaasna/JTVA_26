# Riietuse nõuandja
# Programm küsib nime, temperatuuri ja vihma
# ning soovitab, mida selga panna.



nimi = input("Sisesta oma nimi: ").strip()

if not nimi.isalpha():
    print("Nimi peab olema ainult tähtedest!")
    nimi = "sõber"


nimi = nimi.capitalize() #panin nimi.capitalize() kuna siis nimed kõik suure algustähega


try:
    temp = float(input("Mitu kraadi on õues? "))    #muutsin floatiks
except ValueError:
    print("Temperatuur peab olema arv! Võtan 0 kraadi.")
    temp = 0     

vihm = input("Kas sajab vihma? (jah/ei) ").strip().lower() #lisasin .lower() funktsiooni


    #tuule kiirus
try:
    tuul = float(input("Kui tugev on tuul (m/s)?"))
except ValueError:
    print("Tuule kiirus peab olema arv! Võtan 0 m/s.")
    tuul = 0
  

if temp < -10:
    riided = "talvejope, müts ja kindad"
elif temp < 5:
        riided = "soe jope ja müts"      #muutsin temperatuuride asukohad
elif temp < 15:
    riided = "kerge jope"
else:
    riided = "T-särk"

if vihm == "jah": #panin võrdusmärgi
    riided += " ja vihmavari" #+ märgi panin = märgi ette

print(f"{nimi}, õues on {temp} kraadi. Pane selga: {riided}.") #lisasin ümarsule taha f tähe, ning tõstsin print if alla kuna muidu kui ei saja siis ei väljasta üldse

if temp >= 25 and vihm != "jah": #vahetasin or, asemele panin and
    print("Ära unusta päikesekreemi!")
elif temp <= -20:
    print("Väga külm! Mõtle, kas pead üldse välja minema.")
