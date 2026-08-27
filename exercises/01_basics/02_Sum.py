# faire la somme de deux nombres en python
# la fonction input() permet de demander à l'utilisateur de saisir une valeur
# la fonction map() permet de convertir les valeurs saisies en entiers
# la fonction split() permet de séparer les valeurs saisies par un espace
a, b = map(int, input("Entrez deux nombres séparés par un espace : ").split())
print( a,"+", b, "=", a + b)