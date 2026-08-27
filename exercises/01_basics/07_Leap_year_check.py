# Vérifier si une année est bissextile en python
year = int(input("Entrez une année : "))
if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0):
    print(year, "est une année bissextile")
else:
    print(year, "n'est pas une année bissextile")