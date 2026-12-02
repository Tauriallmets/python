#24.11 Tauri Allmets

# #Kasuta etteantud loendit ja toesta nõutud operatsioonid. Lisa igale tegevusele kommentaar ja vasta täislausega
#     Kuva mõõdetava kuu nimetus
#     Kuva viimase mõõtmise tulemus
#     Kuva ainult temperatuurid
#     Leia kuu maksimaalne ja minimaalne temperatuur
#     Leia kuu keskmine temperatuur
#     Mitu korda esines -20 kraadi
#     Eemalda element nr 5
#     Lisa 5. elemendi kohale temperatuur, mis on sinu vanus
#     Sorteeri temperatuurid nimekirjas kasvavas järjekorras ja kuva loend

temp = ["jaanuar",-16,-12,-15,-20,0,-1,-20,-2,-20,-14,-18,-8,2,-1,-14,-7,-15,-17,-6,-17,-17,-7,0,3,-20,-17,-15,-8,-12,3]

print("kuu:",temp[0])
print("viimane",temp[-1])
print("tempid:",temp[1:])

print("Min:",min(temp[1:]),"Max:",max(temp[1:]))
print("keskmine:",sum(temp[1:])/len(temp[1:]))
kokku = 0 
for t in temp:
    if t == -20:
        kokku = kokku + 1
print("otsitav -20:", kokku)
temp.pop(5)
temp.insert(5,17)
temp.pop(0)
temp.sort()
print(temp)





#minu album 
# album = ["1. ALIKA – “Bridges”", "2. Anett x Fredi – “Read Between The Lines”", "3. villemdrillem – “leekiv armastus”", "4. Clicherik & Mäx – “PAKSUD”", "5. nublu – “ära ärata”", "6. NOËP – “Move Your Feet”", "7. Trad.Attack! – “Bring It On”", "8. Bedwetters – “It Is What It Is”", "9. Reket – “Panama paberid”", "10. Grete Paia – “Võluväel”",]

#kuvab kõik lood
for lugu in album:
    print(lugu)

#Küsin kasutajalt loo numbrit
valik = int(input("vali lugu: "))
#kuvan valiku ja korrigeerin -1
print(album[valik-1])

















