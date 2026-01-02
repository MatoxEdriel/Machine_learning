import numpy as np
import matplotlib.pyplot as plt

king  = np.array([0.99, 0.90])
man   = np.array([0.01, 0.95])
woman = np.array([0.01, 0.05])

analogia = king - man + woman

def draw_vector(v, color, label):
    plt.arrow(
        0, 0,
        v[0], v[1],
        head_width=0.02,
        length_includes_head=True,
        color=color
    )
    plt.text(v[0], v[1], label)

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
plt.title("Analogía Vectorial con NumPy")

plt.show()