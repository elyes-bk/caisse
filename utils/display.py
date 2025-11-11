def display_var(nom_boutique:str,produit:str, prix_unitaire:float, quantite_stock:int,tva:float,compte_client:int,compte_boutique:int) -> None:

    #affichage variable 
    print(f'Bienvenu chez: {nom_boutique}, profitez de nos remises sur les {produit}')
    print(f"Actuellement au prix de {prix_unitaire}€, il reste uniquement {quantite_stock} produit en stock")
    print(f"Taux de TVA: {tva * 100}%")
    print(f"Votre compte client: {compte_client}, compte boutique: {compte_boutique}.")
    print()

def display_price(prix_ttc:float,prix_unitaire:float) -> None:
    #affichage prix
    print(f"prix HT: {prix_unitaire}")
    print(f"prix TTC: {prix_ttc}€")
    print()

def display_stock(quantite:int, price:float)->None:
    if quantite < 10 : print("Stock bientôt épuisé !!")
    elif quantite < 15 and quantite > 10 and price > 5:
        print("!! Attention produit presque en ruptures")

def display_ticket(nom_boutique:str, produit:str, quantite_achete:int, prix_tva:str, total_ht:str, total_ttc:str)->None:
    print(f" ____________________________________________")
    print(f"|--------------------------------------------|")
    print(f"|{nom_boutique}                                   |")
    print(f"|--------------------------------------------|")
    print(f"|Produit                            qté ht   |")
    print(f"|{produit}.........................{quantite_achete} {total_ht}|")
    print(f"|                                            |")
    print(f"|                           Total HT : {total_ht}|")
    print(f"|                                TVA :  {prix_tva}|")
    print(f"|                           Prix TTC : {total_ttc}|")
    print(f"|____________________________________________|")


def display_type(nom_boutique:str, produit:str, prix_unitaire:float, quantite:int, tva:float, compte_client:int, compte_boutique:int) -> None:
    print(f"Type de {nom_boutique} est {type(nom_boutique)}")
    print(f"Type de {produit} est {type(produit)}")
    print(f"Type de {prix_unitaire} est {type(prix_unitaire)}")
    print(f"Type de {quantite} est {type(quantite)}")
    print(f"Type de {tva} est {type(tva)}")
    print(f"Type de {compte_client} est {type(compte_client)}")
    print(f"Type de {compte_boutique} est {type(compte_boutique)}")