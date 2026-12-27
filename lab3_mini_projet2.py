while True:
    print("\n===Menu===")
    print("1.calculer une réduction")
    print("2.Quitter")
    choix =input("votre choix(1/2):").strip()
    if choix=="2":
        print("Au revoir!")
        break
    if choix != "1":
        print("choix invalide.Entrer 1 ou 2:")
        continue
    while True:
        try:
           prix_initial = float(input("Prix du produit (€) : "))
        except ValueError:
           print("Saisie invalide pour le prix.")
        exit(1)
        if prix_initial <= 0 :
             print("erreur! le prix initiale doit etre > 0")
        statut = input("Êtes-vous étudiant ? (o/n) ").strip().lower()
        fidelite = input("Fidélité (en années) : ").strip()
        try:
          fidelite = int(fidelite)
        except ValueError:
         print("Saisie invalide pour la fidélité.")
        exit(1)
        reduction = 0.0

        if statut == "o":
             reduction += prix_initial * 0.10
             print("reduction pourétudiant =",reduction)
        if fidelite >= 5:
             reduction += prix_initial * 0.15
             print("reduction pour fidelite=",prix_initial * 0.15)
        if prix_initial > 100:
             reduction += 5.0 
             print("reduction prix > 100 =",5.0)
        prix_final = prix_initial - reduction
        if prix_final < 0:
           prix_final = 0.0
        print(f"Réduction totale : {reduction:.2f} €")
        print(f"Prix final : {prix_final:.2f} €")
        exit(0)