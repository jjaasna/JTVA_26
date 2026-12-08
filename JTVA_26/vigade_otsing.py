
from math import * # oli valesti pandud seega panin õigesti
import math

print("Ruudu karakteristikud")

a = int(input("Sisesta ruudu külje pikkus =>")) #panin int() kuna see tahab ,et ma sisestaks külje pikkuse ja ""

S = a ** 2 

print("Ruudu pindala on", S)

P = 4 * a 

print("Ruudu ümbermõõt", P) # '' oli pandud lõppu, vahetasin " vastu

di = a * math.sqrt(2) # jätsin vahed sisse 

print("Ruudu diagonaal", round(di,2)) 

print()

print("Ristküliku karakteristikud") #võtsin ära )

b = int(input("Sisesta ristküliku 1. külje pikkus => ")) # panin int ette

c = int(input("Sisesta ristküliku 2. külje pikkus => ")) #panin int ette

S = b * c

print("Ristküliku pindala", S) # parandasin ""

P =  2*(a+b) #panin * 

print("Ristküliku ümbermõõt", P) 

di=math.sqrt(b*2+c*2) 

print("Ristküliku diagonaal", round(di)) #panin lõppu )

print()

print("Ringi karakteristikud") 

r = int(input("Sisesta ringi raadiusi pikkus => "))# '' oli " asemel

d = 2 * r 

print("Ringi läbimõõt", d) # koma oli puudu

S = pi * r *2 # () võtsin ära

print("Ringi pindala", round(S)) #panin 2*pi*r võtsin pi() ära

C = 2 * pi * r

print("Ringjoone pikkus ", round(C)) #panin )