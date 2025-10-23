lista_zakupow = {
    "piekarnia": ["Chleb", "pączek", "bułki"],
    "Warzywniak": ["marchew", "seler", "Rukola"],
}

print("\nLista zakupów:\n")

liczba_produktow = 0
for sklep, rzeczy in lista_zakupow.items():
    print(f"Idę do {sklep.title()} i kupuję tam {', '.join(r.title() for r in rzeczy)}.")
    liczba_produktow += len(rzeczy)   

print(f"W sumie kupuję {liczba_produktow} produktów.\n")

print("Specjalne pozdrowienia dla Mojego Wspaniałego Mentora Macieja <3 ")