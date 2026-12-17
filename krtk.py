import random

# Lista krotek: (Kategoria, Nazwa obiektu)
obiekty_azji = [
    # Niziny
    ("Niziny", "Nizina Zachodniosyberyjska"),
    ("Niziny", "Nizina Indusu"),
    ("Niziny", "Nizina Gangesu"),
    ("Niziny", "Nizina Chińska"),
    ("Niziny", "Nizina Kołymska"),
    ("Niziny", "Nizina Mezopotamska"),
    ("Niziny", "Nizina Turańska"),
    ("Niziny", "Nizina Mandżurska"),

    # Wyżyny
    ("Wyżyny", "Wyżyna Tybetańska"),
    ("Wyżyny", "Wyżyna Środkowosyberyjska"),
    ("Wyżyny", "Wyżyna Irańska"),
    ("Wyżyny", "Wyżyna Mongolska"),
    ("Wyżyny", "Pogórze Kazachskie"),
    ("Wyżyny", "Wyżyna Lessowa"),

    # Góry
    ("Góry", "Himalaje"),
    ("Góry", "Elbrus"),
    ("Góry", "Sajany"),
    ("Góry", "Ałtaj"),
    ("Góry", "Góry Południowochińskie"),
    ("Góry", "Góry Czerskiego"),
    ("Góry", "Kaukaz"),
    ("Góry", "Taurus"),
    ("Góry", "Hindukusz"),
    ("Góry", "Karakorum"),
    ("Góry", "Góry Jabłonowe"),
    ("Góry", "Góry Stanowe"),
    ("Góry", "Góry Wierchojańskie"),
    ("Góry", "Góry Czukockie"),
    ("Góry", "Góry Kołymskie"),
    ("Góry", "Góry Pontyjskie"),

    # Morza, zatoki i cieśniny
    ("Morza i zatoki", "Morze Karskie"),
    ("Morza i zatoki", "Morze Ochockie"),
    ("Morza i zatoki", "Morze Japońskie"),
    ("Morza i zatoki", "Morze Żółte"),
    ("Morza i zatoki", "Morze Wschodniochińskie"),
    ("Morza i zatoki", "Morze Południowochińskie"),
    ("Morza i zatoki", "Morze Filipińskie"),
    ("Morza i zatoki", "Morze Arabskie"),
    ("Morza i zatoki", "Zatoka Bengalska"),
    ("Morza i zatoki", "Morze Kaspijskie"),
    ("Morza i zatoki", "Zatoka Perska"),
    ("Morza i zatoki", "Zatoka Omańska"),
    ("Morza i zatoki", "Morze Jawajskie"),
    ("Morza i zatoki", "Zatoka Tajlandzka"),
    ("Morza i zatoki", "Morze Czukockie"),
    ("Morza i zatoki", "Zatoka Adeńska"),
    ("Morza i zatoki", "Cieśnina Beringa"),

    # Rzeki i jeziora
    ("Rzeki i jeziora", "Tygrys"),
    ("Rzeki i jeziora", "Eufrat"),
    ("Rzeki i jeziora", "Indus"),
    ("Rzeki i jeziora", "Ob"),
    ("Rzeki i jeziora", "Jenisej"),
    ("Rzeki i jeziora", "Lena"),
    ("Rzeki i jeziora", "Amur"),
    ("Rzeki i jeziora", "Huang He"),
    ("Rzeki i jeziora", "Jangcy"),
    ("Rzeki i jeziora", "Ganges"),
    ("Rzeki i jeziora", "Brahmaputra"),
    ("Rzeki i jeziora", "Mekong"),
    ("Rzeki i jeziora", "Jezioro Bajkał"),

    # Półwyspy
    ("Półwyspy", "Półwysep Arabski"),
    ("Półwyspy", "Półwysep Indyjski"),
    ("Półwyspy", "Półwysep Malajski"),
    ("Półwyspy", "Półwysep Indochiński"),
    ("Półwyspy", "Półwysep Koreański"),
    ("Półwyspy", "Półwysep Kamczatka"),
    ("Półwyspy", "Półwysep Jamał"),

    # Wyspy
    ("Wyspy", "Borneo"),
    ("Wyspy", "Malediwy"),
    ("Wyspy", "Japonia"),
    ("Wyspy", "Jawa"),
    ("Wyspy", "Sumatra"),
    ("Wyspy", "Celebes"),
    ("Wyspy", "Timor"),

    # Pustynie
    ("Pustynie", "Pustynia Gobi")
]

def losuj_do_nauki():
    # Kopia listy i przetasowanie, żeby obiekty nie powtarzały się przed przejściem całej puli
    pula = obiekty_azji.copy()
    random.shuffle(pula)
    
    print(f"Załadowano {len(pula)} obiektów. Naciśnij ENTER, aby wylosować (wpisz 'q', aby zakończyć).\n")
    
    for nr, (kategoria, nazwa) in enumerate(pula, start=1):
        wybor = input(f"[{nr}/{len(pula)}] Losuj obiekt -> ")
        if wybor.strip().lower() == 'q':
            print("Zakończono.")
            break
        print(f"  Wylosowano: {nazwa}  (Kategoria: {kategoria})\n")
    else:
        print("Przerobiłeś już wszystkie 75 obiektów z listy!")

if __name__ == "__main__":
    losuj_do_nauki()
