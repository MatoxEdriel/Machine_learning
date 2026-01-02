import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# 1. Tus vectores
king  = np.array([0.99, 0.90, 0.05])
man   = np.array([0.01, 0.95, 0.05])
woman = np.array([0.01, 0.05, 0.95])
# Calculamos la "Queen" teórica usando tu lógica
queen = king - man + woman 

# 2. Definimos el "Papel" (La Neurona)
# Queremos separar por GÉNERO (Z alto vs Z bajo).
# Así que damos importancia (peso) solo a Z.
# w = [peso_x, peso_y, peso_z]
w = np.array([0.0, 0.0, 1.0]) 
b = -0.5  # El umbral (bias). Queremos cortar en 0.5

# 3. Función para generar el plano matemático
def calcular_plano(x, y, w, b):
    # Despejamos z de la ecuación: w1*x + w2*y + w3*z + b = 0
    # z = (-w1*x - w2*y - b) / w3
    return (-w[0]*x - w[1]*y - b) / w[2]

# Configuración gráfica
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')


ax.scatter(*king, color='blue', s=100, label='King (Male)')
ax.scatter(*man, color='blue', s=100, label='Man (Male)')
ax.scatter(*woman, color='red', s=100, label='Woman (Female)')
ax.scatter(*queen, color='red', s=100, marker='*', label='Queen (Female - Calculada)')


xx, yy = np.meshgrid(np.linspace(-0.5, 1.5, 10), np.linspace(-0.5, 1.5, 10))

# Calculamos la altura (z) del papel en cada punto de esa malla
zz = calcular_plano(xx, yy, w, b)

# Dibujamos la superficie
ax.plot_surface(xx, yy, zz, alpha=0.3, color='green')
# -----------------------------

ax.set_xlabel('X (Realeza?)')
ax.set_ylabel('Y (Humanidad?)')
ax.set_zlabel('Z (Género?)')
ax.set_title('El "Papel" que separa Hombres de Mujeres')
ax.legend()
plt.show()