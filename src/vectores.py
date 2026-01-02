def analogia(king, man, woman):
    return [
        round(king[i] - man[i] + woman[i], 2)
        for i in range(len(king))
    ]


def suma_vectores(a, b):
    return [
        round(a[i] + b[i], 2)
        for i in range(len(a))
    ]