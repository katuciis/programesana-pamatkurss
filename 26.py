"""
Autors: Katrīna Brice
Datums: 06.12.2026.
Spēles mērķis: Sagatavot varoni cīņai un noskaidrot, kurš spēlētājs guvis lielāko uzvaras punktu skaitu.
"""
vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients: "))
# Aprēķins, izmantojot 3 dažādus operatorus: ** (kāpināšana), * (reizināšana), / (dalīšana)
rezultats = (speks ** 2) * veiksme / 2

# Rezultāta izvade ar f-string, nodrošinot tieši vienu ciparu aiz komata (.1f)
print(f"{vards} duelī iegūst {rezultats:.1f} punktus!")
