

####################################################

#Autor: Thales Marques Medeiros

####################################################

import numpy as np
import matplotlib.pyplot as plt

def plot_wave_pattern_even_m0(a=50e-3, thdeg=74.4, n2=1, n1=2, f=4.5e9, EO=1):
    th = np.pi * thdeg / 180
    w = 2 * np.pi * f
    c = 2.998e8
    b = (w / c) * n1
    n21 = n2 / n1
    sin_squared = (np.sin(th) ** 2) - (n21 ** 2)
    alpha = b * np.sqrt(sin_squared)  # Ensure non-negative value

    # Generate x and Ey for the first half of the interval
    x_first_half = np.arange(-a / 2, 0, a / 40)
    Ey_first_half = EO * np.cos(b * np.cos(th) * x_first_half)

    # Generate x and Ey for the second half of the interval
    x_second_half = np.arange(0, a / 2, a / 40)
    Ey_second_half = EO * np.cos(b * np.cos(th) * x_second_half)

    # Combine the first and second halves
    x = np.concatenate((x_first_half, x_second_half))
    Ey = np.concatenate((Ey_first_half, Ey_second_half))

    # Generate x and Ey for the low-frequency component
    x_low = np.arange(-2 * a / 2, -a / 2, a / 40)
    Ey_low = EO * np.cos(b * np.cos(th) * a / 2) * np.exp(alpha * (x_low + a / 2))

    # Generate x and Ey for the high-frequency component
    x_high = np.arange(a / 2, 2 * a / 2, a / 40)
    Ey_high = EO * np.cos(b * np.cos(th) * a / 2) * np.exp(-alpha * (x_high - a / 2))

    # Combine low-frequency, total, and high-frequency arrays
    Ey_combined = np.concatenate((Ey_low, Ey, Ey_high))

    # Plot the combined wave pattern
    plt.figure(figsize=(8, 6))
    plt.plot(np.concatenate((x_low, x, x_high)), Ey_combined, 'k', label='Combined Wave Pattern')

    plt.title('Combined Wave Pattern')
    plt.xlabel('x')
    plt.ylabel('Ey')
    plt.legend()
    plt.grid(True)
    plt.show()



def plot_wave_pattern_even_m2(a=50e-3, thdeg=39.8, n2=1, n1=2, f=4.5e9, EO=1):
    th = np.pi * thdeg / 180
    w = 2 * np.pi * f
    c = 2.998e8
    b = (w / c) * n1
    n21 = n2 / n1
    sin_squared = (np.sin(th) ** 2) - (n21 ** 2)
    alpha = b * np.sqrt(sin_squared)  # Ensure non-negative value

    # Generate x and Ey for the first half of the interval
    x_first_half = np.arange(-a / 2, 0, a / 40)
    Ey_first_half = EO * np.cos(b * np.cos(th) * x_first_half)

    # Generate x and Ey for the second half of the interval
    x_second_half = np.arange(0, a / 2, a / 40)
    Ey_second_half = EO * np.cos(b * np.cos(th) * x_second_half)

    # Combine the first and second halves
    x = np.concatenate((x_first_half, x_second_half))
    Ey = np.concatenate((Ey_first_half, Ey_second_half))

    # Generate x and Ey for the low-frequency component
    x_low = np.arange(-2 * a / 2, -a / 2, a / 40)
    Ey_low = EO * np.cos(b * np.cos(th) * a / 2) * np.exp(alpha * (x_low + a / 2))

    # Generate x and Ey for the high-frequency component
    x_high = np.arange(a / 2, 2 * a / 2, a / 40)
    Ey_high = EO * np.cos(b * np.cos(th) * a / 2) * np.exp(-alpha * (x_high - a / 2))

    # Combine low-frequency, total, and high-frequency arrays
    Ey_combined = np.concatenate((Ey_low, Ey, Ey_high))

    # Plot the combined wave pattern
    plt.figure(figsize=(8, 6))
    plt.plot(np.concatenate((x_low, x, x_high)), Ey_combined, 'k', label='Combined Wave Pattern')

    plt.title('Combined Wave Pattern')
    plt.xlabel('x')
    plt.ylabel('Ey')
    plt.legend()
    plt.grid(True)
    plt.show()

def plot_wave_pattern_odd(a=50e-3, thdeg=57.9, n2=1, n1=2, f=4.5e9, EO=1):
    th = np.pi * thdeg / 180
    w = 2 * np.pi * f
    c = 2.998e8
    b = (w / c) * n1
    n21 = n2 / n1
    sin_squared = (np.sin(th) ** 2) - (n21 ** 2)
    alpha = b * np.sqrt(sin_squared)  # Ensure non-negative value

    # Generate x and Ey for the first half of the interval
    x_first_half = np.arange(-a / 2, 0, a / 40)
    Ey_first_half = EO * np.sin(b * np.cos(th) * x_first_half)

    # Generate x and Ey for the second half of the interval
    x_second_half = np.arange(0, a / 2, a / 40)
    Ey_second_half = EO * np.sin(b * np.cos(th) * x_second_half)

    # Combine the first and second halves
    x = np.concatenate((x_first_half, x_second_half))
    Ey = np.concatenate((Ey_first_half, Ey_second_half))

    # Generate x and Ey for the low-frequency component
    x_low = np.arange(-2 * a / 2, -a / 2, a / 40)
    Ey_low = -EO * np.sin(b * np.cos(th) * a / 2) * np.exp(alpha * (x_low + a / 2))

    # Generate x and Ey for the high-frequency component
    x_high = np.arange(a / 2, 2 * a / 2, a / 40)
    Ey_high = EO * np.sin(b * np.cos(th) * a / 2) * np.exp(-alpha * (x_high - a / 2))

    # Combine low-frequency, total, and high-frequency arrays
    Ey_combined = np.concatenate((Ey_low, Ey, Ey_high))

    # Plot the combined wave pattern
    plt.figure(figsize=(8, 6))
    plt.plot(np.concatenate((x_low, x, x_high)), Ey_combined, 'k', label='Combined Wave Pattern')

    plt.title('Electric field Wave Pattern mode=1')
    plt.xlabel('x')
    plt.ylabel('Ey')
    plt.legend()
    plt.grid(True)
    plt.show()





def plot_wr30_cutoff_frequencies():
    def cutoff_frequency(m, n, a, b, epsilon_r=1):
        c = 3e8  # Speed of light in m/s
        fc = (c / (2 * np.sqrt(epsilon_r))) * (1 / np.sqrt((m / a)**2 + (n / b)**2))
        return fc / 1e3  # Convert to GHz

    # WR30 waveguide dimensions
    a_wr30 = 7.112e-3  # meters
    b_wr30 = 3.556e-3  # meters

    # Mode indices
    modes = [(m, n) for m in range(1, 5) for n in range(1, 3)]

    # Calculate cut-off frequencies
    cut_off_frequencies = [cutoff_frequency(m, n, a_wr30, b_wr30) for m, n in modes]

    # Plot cut-off frequencies
    plt.figure(figsize=(10, 6))
    plt.plot(range(1, 9), cut_off_frequencies, marker='o', linestyle='-', color='b')

    # Annotate cut-off frequency values
    for i, txt in enumerate(cut_off_frequencies):
        plt.annotate(f'{txt:.2f} KHz', (i + 1, txt), textcoords="offset points", xytext=(5, 0), ha='left')

    plt.title('Frequência de corte para os primeiros oito modos de WR30 ')
    plt.xlabel('Modo')
    plt.ylabel('Frequência de corte (KHz)')
    plt.grid(True)
    plt.show()
