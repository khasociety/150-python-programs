# Calculatrice simple en python (addition, soustraction, multiplication, division)
print("Bienvenue dans la calculatrice simple !")
# Demander à l'utilisateur de saisir deux nombres
a = float(input("Entrez le premier nombre : "))
operation = input("Entrez l'opération (+, -, *, /) : ")
b = float(input("Entrez le deuxième nombre : "))
if operation == "+":
    print(a, "+", b, "=", a + b)
elif operation == "-":
    print(a, "-", b, "=", a - b)
elif operation == "*":
    print(a, "*", b, "=", a * b)
elif operation == "/":
    if b != 0:
        print(a, "/", b, "=", a / b)
    else:
        print("Erreur : division par zéro")
else:
    print("Opération invalide") 