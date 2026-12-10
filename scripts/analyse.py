from sudouest.detect import est_du_sud_ouest, trouver_dans_phrase


def main() -> None:
    saisie = input("Entrez un mot, une expression ou une phrase : ")
    if est_du_sud_ouest(saisie):
        print(f"« {saisie} » est du Sud-Ouest !")
        return
    trouves = trouver_dans_phrase(saisie)
    if trouves:
        print("Ta phrase contient du Sud-Ouest : " + ", ".join(trouves))
    else:
        print(f"« {saisie} » n'est pas du Sud-Ouest :(")


if __name__ == "__main__":
    main()
