# Vérifier si un nombre est positif, négatif ou zéro en python
n = int(input("Entrez un nombre : "))
if n > 0:
    print(n, "est un nombre positif")
elif n < 0:
    print(n, "est un nombre négatif")
else:
    print(n, "est zéro")