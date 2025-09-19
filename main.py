from math import sqrt

#### Fonction secondaire
def isprime(p):
    if p <= 1:
        return False
    premier = True
    for d in range(2, int(sqrt(p)) + 1):
        if p % d == 0:
            premier = False
            break
    return premier

#### Fonction principale
def main():
    # Exemple d'utilisation pour l'affichage demandé
    n = 731
    if isprime(n):
        print(f"{n} : True")
    else:
        # Trouver les diviseurs pour l'affichage
        for d in range(2, int(sqrt(n)) + 1):
            if n % d == 0:
                print(f"{n} = {d} x {n//d} : False")
                break

    n = 733
    if isprime(n):
        print(f"{n} : True")
    else:
        # Trouver les diviseurs pour l'affichage
        for d in range(2, int(sqrt(n)) + 1):
            if n % d == 0:
                print(f"{n} = {d} x {n//d} : False")
                break

    # Affichage des nombres premiers jusqu'à 100
    for n in range(100):
        if isprime(n):
            print(n, end=", ")
    print()

if __name__ == "__main__":
    main()
