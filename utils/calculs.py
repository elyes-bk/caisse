
#calculer prix ttc unitaire
def calcule_ttc(prix_unitaire:float, tva:float) ->float:
    prix_ttc = prix_unitaire * (1 + tva)
    return round(prix_ttc,2)

#calculer prix ttc et ht total
def calcule_total(prix_unitaire:float, prix_ttc:float,quantite:int)->float:
    sommes_ht:float=prix_unitaire*quantite
    sommes_ttc:float = prix_ttc * quantite
    sommes_tva:float = sommes_ht - sommes_ttc
    return round(sommes_ht,2), round(sommes_ttc,2), round(sommes_tva,2)
    
#maj stock
def calcule_stock(quantite:int,achat_client:int)->int:
    return quantite - achat_client
