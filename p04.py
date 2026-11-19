# 19.11.26 Tauri Allmets

#Ringi pindala ja Turtle
#Kirjuta programm, mis kasutab Turtle graafikat joonistamaks ringi ning arvutab ja kuvab konsoolis ringi pindala ja ümbermõõdu.
import turtle
try:
    r= int(input("sisesta raadius: "))
    S = 3.14 * r **2
    p= 2 * 3.14 * r
    turtle.circle(r)
    print(S, p)
except ValueError:
    print("urror")

turtle.circle(r)
turtle.done()

#Faili allalaadimine
#Kirjuta programm, mis aitab arvutada, kui kaua kulub aega faili allalaadimiseks.
try:
    kiirus = int(input("sisesta kiirus MB/s: "))
    suurus = int(input("sisesta suurus MB: "))
    if kiirus ==0:
        print("nulliga ei saa jagada")
    vastus = suurus / kiirus

    print(int(vastus))
except ValueError:
    print("mingi jama")
    
# Aia Pikkus
#Kirjuta programm, mis aitab aiapidajal arvutada aia ümbermõõtu.
x = int(input("sisesta külg 1: "))
y = int(input("sisesta külg 2: "))
pikkus = (x + y) * 2

print(f"Aia kogupikkus on {pikkus} meetrit.")


