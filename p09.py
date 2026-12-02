#Tauri Allmets 02.12.26

#Leia kõik arvud vahemikus 200 kuni 320, mis jaguvad 7-ga, kuid ei jagu 5-ga.
#Prindi need arvud komadega eraldatult ühele reale
for i in range (200,321):
    if i%7==0 and i%5!=0:
        print(i, end=", ")



#Genereeri ja kuva arvud arvud 1-20
for i in range(1,21):
    print(i, end=" ")
    
    
# Leia paaris ja paaritud arvud ning lisa oma loendisse
# Kuva paaris ja paritute arvude summad
numbrid= [60, 5, 4, 42, 99, 67, 47, 22, 34, 8, 85, 50, 94, 39, 54, 83, 27, 40, 17, 75]
paarid = []
paaritud = []
for nr in numbrid:
    if nr%2==0:
        print(nr,"paaris")
        paarid.append(nr)
    else:
        print(nr,"- paaritu")
        paaritud.append(nr)

print("paaris summa:", sum(paarid))
print("paaritute summa:",sum(paaritud))


