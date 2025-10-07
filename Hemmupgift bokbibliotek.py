#huvudlistan ska heta bibliotek
Bibliotek = []

#meny där man kan välja att lägga till, ta bort, söka, få alla böcker, redigera och sedan avsluta programmet.
while True: #kommer alltid komma fram tills den blir false
    print("\n[L]ägg till en bok")#val alternativ
    print("[T]a bort en bok")
    print("[S]ök efter en bok")
    print("[B]oklista")
    print("[R]edigera")
    print("[A]vsluta")
    BiblotekMeny = input(":") #Här gjorde jag så att inputen är under meny valen så att det ser snyggare ut

    if BiblotekMeny.upper() == "L":#Användaren skriver bokstaven L, det matchar detta svar och då väljs detta som alternativ
        Name = input("skriv bokens namn: ")#Användaren får skriva bokens namn
        Name = Name.lower()#som sedan skrivs i liten text så att programmet inte är känsligt för stora och små bokstäver
        Auther = input("skriv författarens namn: ")
        Year = int(input("skriv året boken lades ut: "))
        Bok = {"namn":Name, "författare":Auther, "årtal":Year}#Sedan blir boken en dictionary med alla inputs med
        Bibliotek.append(Bok)#sedan läggs dictionaryn till i listan
        print("\nDin bok har lagts till")#och det skrivs till användaren
    
    elif BiblotekMeny.upper() == "T":#Om T skrivs väljs detta val
        Ta_Bort= input("Vilken bok vill du ta bort? ")#Användaren nämner en bok
        Ta_bort= Ta_Bort.lower()#svaret skrivs i små bokstäver för att inte vara känslig
        for index, p in enumerate(Bibliotek):#Man tar bort en dictionary i bibloteket
            if Ta_Bort == p["namn"]:#om säkningen matchar ett namn på en bok
                del Bibliotek[index]#så tas dictionaryn/boken bort
                print("\nBoken har blivit borttagen")#sedan visas det för användaren

    elif BiblotekMeny.upper()=="S":
        search = input("sök: ")
        search = search.lower()
        for book in Bibliotek:#en for loop för att få fram rätt bok
            if search == book["namn"]:#om användarens sökning matchar
                print(book["namn"],book["författare"],book["årtal"])#printas all information om boken vars namn matchar sökningen
            elif search != book["namn"]:
                print("\nDin bok hittades inte")#om boken inte hittas får användaren reda på det
    
    elif BiblotekMeny.upper()=="B":
        Sort_val= input("Vill du sortera böckerna? [ja] eller [nej]: ")#sortera eller ej
        if Sort_val == "nej":
            for böcker in Bibliotek:
                print(böcker["namn"],böcker["författare"],böcker["årtal"])#om nej printa alla böcker i ordningen de lades till
        elif Sort_val == "ja":
            valet = input("vill du sortera efter[namn],[författare] eller [årtal]?: ")#om ja får man välja namn, författare eller årtal
                
            if valet == "namn":#om namn väljs
                for böcker in sorted(Bibliotek, key=lambda k: k["namn"]):#så används lambda, vilket är att man gör sitt egna vilkor mitt var namn och sen pågrun av sorted så sorteras det så
                    print(böcker["namn"],böcker["författare"],böcker["årtal"])#sen printas det

            elif valet == "författare":#gjorde samma för författare
                for böcker in sorted(Bibliotek, key=lambda k: k["författare"]):
                    print(böcker["namn"],böcker["författare"],böcker["årtal"])

            elif valet == "årtal":#gjorde samma för årtal
                for böcker in sorted(Bibliotek, key=lambda k: k["årtal"]):
                    print(böcker["namn"],böcker["författare"],böcker["årtal"])


    elif BiblotekMeny.upper()=="A":
        break#stoppar programmet

    elif BiblotekMeny.upper()=="R":
        search_R = input("Vilken bok vill du redigera?: ")#Användaren välja en bok
        search_R = search_R.lower()
        for book in Bibliotek:#en forloop för att få fram rätt book
            if search_R == book["namn"]:
                Namn_Författare_Bok = input("Vad vill du redigera?(Författare eller år):" )#val för om författare eller årtal ska redigeras
                Namn_Författare_Bok = Namn_Författare_Bok.lower()

                if Namn_Författare_Bok == "författare":#Om författare väljs
                    författare = input("skriv de nya författaren: ")#får användaren skriva den nya författaren
                    book["författare"] = författare#Sen så byts det till den nya författaren
                    print("Författaren till din bok har redigerats")#och användaren får reda på det

                elif Namn_Författare_Bok == "årtal":#om årtal väljs 
                    årtal = int(input("skriv de nya årtalet: "))#skrivs det nya årtalet
                    book["årtal"] = årtal#Sen så läggs det till
                    print("årtalet till din bok har redigerats")#och användaren får reda på det
                else:
                    print("\nvarken författare eller årtal har valts som alternativ")#Om varken författare eller årtal väljs printas ett felmeddelande

            else:
                print("\ndin bok hittades inte")#och ett felmeddelande om en bok inte väljs