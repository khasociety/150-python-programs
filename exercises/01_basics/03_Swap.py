# Echanger deux nombres en python
a, b = map(int, input("Entrez deux nombres séparés par un espace : ").split())
print("Avant l'échange : a =", a, ", b =", b)
a, b = b, a
print("Après l'échange : a =", a, ", b =", b)