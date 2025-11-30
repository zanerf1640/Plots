import numpy as np
import matplotlib.pyplot as plt

# Data
x = np.linspace(0, 2*np.pi, 400)
x_long = np.linspace(0, 20, 500)
t = np.linspace(0, 2*np.pi, 500)
X, Y = np.meshgrid(np.linspace(-3, 3, 300), np.linspace(-3, 3, 300))
Z = np.sin(X**2 + Y**2)

fig, axs = plt.subplots(2, 2, figsize=(10, 8), constrained_layout=True)
fig.suptitle("ECEN4293 Matplotlib Oscillations & Patterns",
             fontsize=14, fontweight='bold')

# (A) Sin & Cos
ax = axs[0, 0]
# TODO: plot sin and cos with legend, grid, labels
plt.plot(x, np.sin(x), label='sin(x)', color='blue')
plt.plot(x, np.cos(x), label='cos(x)', color = 'orange')
plt.xlabel('x (radians)')
plt.ylabel('Function value')
plt.title('Sine and Cosine Functions')
plt.grid(True)
subplot = plt.subplot(2, 2, 1)
plt.legend(['Sine', 'Cosine'], loc='upper right')
# (B) Damped Oscillation
ax = axs[0, 1]
# TODO: plot exp(-0.1x)*sin(5x)
plt.plot(x_long, np.exp(-0.1*x_long)*np.sin(5*x_long), label = 'Damped Oscillation', color='blue')
plt.xlabel('x (radians)')
plt.ylabel('Amplitude')
plt.title('Damped Oscillation')
plt.grid(True)
subplot = plt.subplot(2, 2, 2)
# (C) 2D Wave Heatmap
ax = axs[1, 0]
# TODO: show Z with imshow and colorbar
plt.imshow(Z, extent=(-3, 3, -3, 3), origin='lower', cmap='viridis', aspect='auto')
plt.colorbar(label='Intensity')
plt.title('2D Wave Heatmap')
subplot = plt.subplot(2, 2, 3)
plt.legend()
# (D) Lissajous Curve
ax = axs[1, 1]
# TODO: plot sin(3t), sin(4t), set equal aspect
plt.plot(np.sin(3*t), np.sin(4*t), label='Lissajous Curve', color='blue')
plt.xlabel('sin(3t)')
plt.ylabel('sin(4t)')
plt.title('Lissajous Curve')
plt.subplot(2, 2, 4)

plt.show()