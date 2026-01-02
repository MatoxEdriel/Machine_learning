from vectores import analogia, suma_vectores


def main():
    king  = [0.99, 0.90, 0.05]
    man   = [0.01, 0.95, 0.05]
    woman = [0.01, 0.05, 0.95]

    print("Analogía:", analogia(king, man, woman))
    print("Suma:", suma_vectores(king, woman))


if __name__ == "__main__":
    main()