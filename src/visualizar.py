import matplotlib.pyplot as plt

king  = [0.99, 0.90]
man   = [0.01, 0.95]
woman = [0.01, 0.05]

analogia = [
    king[0] - man[0] + woman[0],
    king[1] - man[1] + woman[1]
]

def draw_vector(vector, color, label):
    plt.arrow(
        0, 0,
        vector[0], vector[1],
        head_width=0.02,
        length_includes_head=True,
        color=color
    )
    plt.text(vector[0], vector[1], label)

plt.figure(figsize=(6, 6))

draw_vector(man, 'blue', 'man')
draw_vector(woman, 'pink', 'woman')
draw_vector(king, 'red', 'king')
draw_vector(analogia, 'green', 'king - man + woman')

plt.axhline(0, color='gray')
plt.axvline(0, color='gray')

plt.xlim(0, 1.2)
plt.ylim(0, 1.2)
plt.grid()
plt.title("Visualización de Analogía Vectorial")

plt.show()