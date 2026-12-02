#harjutus 1

print("*** Arvu numbrid ***")  # Parandatud jutumärgid
print()

while True:
    try:
        arv = abs(int(input("Sisesta täisarv => ")))  # Lisatud sulg
        break
    except ValueError:  # Lisatud koolon
        print("See ei ole täisarv")

if arv == 0:  # Ühe võrdusmärgi asemel kaks
    print("Nulliga pole mõtet midagi teha")
else:
    kogus = 0
    summa = 0  # Parandatud omistamine
    suurim = 0
    b = arv

    while b > 0:
        number = b % 10
        summa += number  # Parandatud =+ asemel +=
        kogus += 1

        # Lisaülesanne: suurima numbri leidmine
        if number > suurim:
            suurim = number

        b = b // 10  # Parandatud taandus

    print("Arvus on", kogus, "numbrit")  # Lisatud koma
    print("Numbrite summa:", summa)
    print("Suurim number:", suurim)



    #harjutus 2

print("*** Arvu uurimine ***")
print()

while True:  # Lisatud koolon
    try:
        arv = abs(int(input("Sisesta täisarv => ")))  # Lisatud sulg
        break
    except ValueError:
        print("See ei ole täisarv")

if arv == 0:  # Eemaldatud jutumärgid
    print("Nulliga pole mõtet midagi teha")
else:
    b = arv
    summa = 0
    suurim = 0  # Parandatud omistamine

    while b > 0:
        number = b % 10  # Jagamise asemel jäägi leidmine
        summa += number  # Parandatud =+ asemel +=

        if number > suurim:  # Parandatud võrdlusmärk
            suurim = number

        b = b // 10

    print("Numbrite summa:", summa)  # Lisatud koma
    print("Suurim number:", suurim)

    # Lisaülesanne: kontrollime jaguvust kolmega
    if summa % 3 == 0:
        print("Arv jagub 3-ga")
    else:
        print("Arv ei jagu 3-ga")

    print()
    tagurpidi = 0
    b = arv  # Taastame arvu väärtuse

    while b > 0:
        tagurpidi = tagurpidi * 10 + b % 10
        b = b // 10

    print("Tagurpidi arv:", tagurpidi)

    if tagurpidi == arv:  # Parandatud võrdusmärgid
        print("Arv on palindroom")  # Parandatud jutumärgid
    else:  # Lisatud koolon
        print("Arv ei ole palindroom")

#harjutus 3

print("*** Arvude mäng ***")
print()
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
while 1:
    try:
        a =abs(int(input("Sisesta täisarv => "))) #parandatud sulud
        break
    except ValueError:
         print("See ei ole täisarv")
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
if a==0:
    print("Nulliga pole mõtet midagi teha")
else:
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("Määrame, mitu paaris- ja mitu paaritut numbrit arvus on.")
    print()
    c = b = a #parandatud = märgid
    paaris = 0 #parandatud = märgid
    paaritu = 0 #parandatud = märgid
    while b > 0: #parandatud märgi viga
            if b % 2 == 0:
                    paaris += 1 #parandatud märkide asetus =+ +=-ks
            else:
                    paaritu += 1 #parandatud märkide asetus =+ +=-ks
            b = b //10
    
    print("Paaris:", paaris) #lisatud on koma
    print("Paaritu:", paaritu) #lisatud on koma
    print()
#''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("*Pöörame* sisestatud arvu ümber")
    print()
    b=0
    while a > 0: #lisatud koolon
        number = a % 10
        a = a // 10
        b = b * 10
        b += number #parandatud =+ +=-ks
    print("*Pööratud* arv", b)
    print()
#''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("Kontrollime Syracuse’i hüpoteesi") #sulud parandatud
    print()
    if c % 2 == 0: #parandatud = märgid
        print("с - Paaris arv. Jagame 2-ga.")
    else:
        print("с - Paaritu arv. Korrutame 3-ga, liidame 1 ja jagame 2-ga.")
    while c != 1:
            if c % 2 == 0:
                    c == c / 2
            else:
                    c == 3*c + 1 / 2
            print (c, end=" ") # Jutumärgid pandud õigesse kohta
    print()
    print("Teoreem on tõestatud")