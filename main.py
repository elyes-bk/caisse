from utils.calculs import(
    calcule_ttc,
    calcule_total,
    calcule_stock,
    ) 

from utils.display import(
    display_var,
    display_price,
    display_stock,
    display_ticket,
    display_type
)

def main():
    """fonction principale"""

    #création des variable
    nom_boutique: str = "ChossettZ"
    produit:str = "Chaussettes"
    prix_unitaire:float = 5.99
    quantite_stock:int = 20
    tva:float = 0.20
    compte_client:int = 100
    compte_boutique:int = 0

    #afficher var
    display_var(nom_boutique, produit, prix_unitaire, quantite_stock, 
        tva, compte_client, compte_boutique)

    #calcule et afficher prix unitaire ttc
    prix_ttc:float = calcule_ttc(prix_unitaire,tva)
    display_price(prix_ttc,prix_unitaire)

    #demande nombre de paires
    choice=int(input("Combien de paires souhaitez vous ? "))
    print()

    #verifie si la quantité est valide
    if choice < 0 or choice > quantite_stock:
        return

    #calcule prix achat client ttc, ht et tva
    prix_final_ht,prix_final_ttc,tva_final = calcule_total(prix_unitaire,prix_ttc,choice)

    if prix_final_ttc > compte_client:
        print(f"Vous n'avez pas assez pour acheter {choice} paires de {produit}")
        print(f"{quantite_stock} en stock")
        return

    #calcule quantite stock
    quantite_stock = calcule_stock(quantite_stock,choice)
    display_stock(quantite_stock,prix_ttc)

    #debiter compte client
    compte_client= compte_client - prix_final_ttc

    #encaisser dans le compte boutique
    compte_boutique = compte_boutique + prix_final_ttc

    #convertir prix en str
    prix_final_ht_str:str = str(prix_final_ht)
    prix_final_ttc_str:str = str(prix_final_ttc)
    total_tva_str:str = str(tva_final)
    total_ht:str = prix_final_ht_str + "€"
    total_ttc:str = prix_final_ttc_str + "€"
    total_tva:str = total_tva_str + "€"
    
    #afficher le ticket
    display_ticket(nom_boutique,produit,choice,total_tva,total_ht, total_ttc)
    
    print()
    print(f"{compte_client}, {compte_boutique}")

    display_type(nom_boutique, produit, prix_unitaire, quantite_stock, tva, compte_client, compte_boutique)

if __name__ == "__main__":
    main()