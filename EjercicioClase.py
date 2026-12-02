import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(-np.pi, np.pi, 1000)

# Funcion original
f = np.where(t <= 0, 1, np.cos(2*t))

# Serie de Fourier hasta n=5
S = (1/2
     - (8/(3*np.pi))*np.sin(t)
     + (1/2)*np.cos(2*t)
     + (8/(15*np.pi))*np.sin(3*t)
     + (8/(105*np.pi))*np.sin(5*t))

plt.plot(t, f, label="Funcion original")
plt.plot(t, S, label="Fourier n=5")

plt.title("Serie de Fourier")
plt.xlabel("t")
plt.ylabel("f(t)")
plt.grid()
plt.legend()
plt.show()