# Afficher hello world en python 
# print("Hello World")

# conversion de devises en python
# conversion de dollars en cfa
dollars = float(input("Entrez le montant en dollars : "))
taux_de_change = float(input("Entrez le taux de change (1 dollar = ? cfa) : "))
cfa = dollars * taux_de_change
print(f"{dollars:.2f} dollars = {cfa:.2f} CFA")
