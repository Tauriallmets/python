#Tauri Allmets 02.12.26



telefonid={
'Mari': '5957503',
'Toomas': '5719979',
'Kertu': '5201750',
'Siim': '5580027',
'Piret': '5960799',
'Jaan': '5160415',
'Lea': '5760164',
'Mart': '5337951',
'Anni': '5004818',
'Tõnu': '5721873',
'Kai': '5811884',
'Rasmus': '5859489',
'Eva': '5039393',
'Oskar': '5635812',
'Liina': '5696114',
'Peeter': '5560756',
'Sandra': '5257415',
'Heiki': '5207248',
'Kristi': '5703338',
'Urmas': '5400549'
}


# Kuva Rasmuse telefoninumber
print(telefonid["Rasmus"])
# Lisa sõnastikku oma nimi ja telefoninumber
telefonid["Tauri"] = "36363636463636"
# Kustuta Kristi number
telefonid.pop("Kristi")
# Muuda Eva telefoninumbri väärtuseks 55555555
telefonid["Eva"] = "55555555"
# Kuva kõik numbrid
print(telefonid.values())
# Lisa võimalus kasutajal otsida nime järgi telefoninumbreid. Lisa teade, kui otsitavat nime ei leitud.

nimi = input("otsitav nimi: ")
try:
    print(telefonid[nimi])
except:
    print("otsitavat nime pole")