

####################################################

#Autor: Thales Marques Medeiros

####################################################

import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


def step(t, T):
    return (t >= T).astype(float)

def generate_triangular_waveform(Vo, t1, t2, L, z, up, Ro, RL):
    N = 500

    GL = (RL - Ro) / (RL + Ro)
    T = 1e9 * (L / up) / 100
    dt = 2 * (T) / N
    # Initialize variables
    v = np.zeros(N + 1)
    M = 0.5 * Vo / (t2 - t1)

    t = np.zeros(N + 1)
    vo = np.zeros(N + 1)

    # Generate triangular pulse waveform
    for i in range(1, N + 1):
        t[i] = i * dt

        if t[i] < t1:
            vo[i] = 0
        elif t[i] > t1 and t[i] < t2:
            vo[i] = M * (t[i] - t1)
        elif t[i] > t2:
            vo[i] = 0

    # Generate vplus
    Tau = 1e9 * (z / up) / 100
    vplus = np.zeros(N + 1)
    for i in range(1, N + 1):
        ta = i * dt
        if ta > Tau:
            j = int(np.ceil((ta - Tau) / dt))
            vplus[i] = vo[j]

    # Generate vmin
    vmin = np.zeros(N + 1)
    for i in range(1, N + 1):
        ta = i * dt
        tb = 2 * T - Tau
        if ta > tb:
            j = int(np.ceil((ta - tb) / dt))
            vmin[i] = GL * vo[j]

    # Sum of vplus and vmin
    v = vplus + vmin

    return t, v


def generate_square_waveform(Vo, t1, t2, L, z, up, Ro, RL):
    N = 500

    GL = (RL - Ro) / (RL + Ro)
    T = 1e9 * (L / up) / 100
    dt = 2 * (T) / N
    # Initialize variables
    v = np.zeros(N + 1)
    M = Vo  # For a square pulse, the amplitude is the maximum value

    t = np.zeros(N + 1)
    vo = np.zeros(N + 1)

    # Generate square pulse waveform
    for i in range(1, N + 1):
        t[i] = i * dt

        if t1 <= t[i] <= t2:
            vo[i] = M
        else:
            vo[i] = 0

    # Generate vplus
    Tau = 1e9 * (z / up) / 100
    vplus = np.zeros(N + 1)
    for i in range(1, N + 1):
        ta = i * dt
        if ta > Tau:
            j = int(np.ceil((ta - Tau) / dt))
            vplus[i] = vo[j]

    # Generate vmin
    vmin = np.zeros(N + 1)
    for i in range(1, N + 1):
        ta = i * dt
        tb = 2 * T - Tau
        if ta > tb:
            j = int(np.ceil((ta - tb) / dt))
            vmin[i] = GL * vo[j]

    # Sum of vplus and vmin
    v = vplus + vmin

    return t, v



def generate_unit_step_waveform(Vo, t1, t2, L, z, up, Ro, RL):
    N = 500

    GL = (RL - Ro) / (RL + Ro)
    T = 1e9 * (L / up) / 100
    dt = 2 * (T) / N
    # Initialize variables
    v = np.zeros(N + 1)
    M = Vo  # For a unit step, the amplitude is the maximum value

    t = np.zeros(N + 1)
    vo = np.zeros(N + 1)

    # Generate unit step waveform (Heaviside function)
    for i in range(1, N + 1):
        t[i] = i * dt

        if t[i] >= t1:
            vo[i] = M
        else:
            vo[i] = 0

    # Generate vplus
    Tau = 1e9 * (z / up) / 100
    vplus = np.zeros(N + 1)
    for i in range(1, N + 1):
        ta = i * dt
        if ta > Tau:
            j = int(np.ceil((ta - Tau) / dt))
            vplus[i] = vo[j]

    # Generate vmin
    vmin = np.zeros(N + 1)
    for i in range(1, N + 1):
        ta = i * dt
        tb = 2 * T - Tau
        if ta > tb:
            j = int(np.ceil((ta - tb) / dt))
            vmin[i] = GL * vo[j]

    # Sum of vplus and vmin
    v = vplus + vmin

    return t, v
def generate_sine_waveform(Vo, t1, t2, L, z, up, Ro, RL):
    N = 500

    GL = (RL - Ro) / (RL + Ro)
    T = 1e9 * (L / up) / 100
    dt = 2 * (T) / N
    # Initialize variables
    v = np.zeros(N + 1)
    A = Vo  # Amplitude of the sine wave

    t = np.zeros(N + 1)
    vo = np.zeros(N + 1)

    # Generate sine waveform
    for i in range(1, N + 1):
        t[i] = i * dt

        if t[i] >= t1 and t[i] <= t2:
            vo[i] = A * np.sin(2 * np.pi * (t[i] - t1) / (t2 - t1))
        else:
            vo[i] = 0

    # Generate vplus
    Tau = 1e9 * (z / up) / 100
    vplus = np.zeros(N + 1)
    for i in range(1, N + 1):
        ta = i * dt
        if ta > Tau:
            j = int(np.ceil((ta - Tau) / dt))
            vplus[i] = vo[j]

    # Generate vmin
    vmin = np.zeros(N + 1)
    for i in range(1, N + 1):
        ta = i * dt
        tb = 2 * T - Tau
        if ta > tb:
            j = int(np.ceil((ta - tb) / dt))
            vmin[i] = GL * vo[j]

    # Sum of vplus and vmin
    v = vplus + vmin

    return t, v




class WaveformGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Waveform Generator")

        # Variables for input values
        self.Vo_var = tk.DoubleVar()
        self.t1_var = tk.DoubleVar()
        self.t2_var = tk.DoubleVar()
        self.L_var = tk.DoubleVar()
        self.z_var = tk.DoubleVar()
        self.up_var = tk.DoubleVar()
        self.Ro_var = tk.DoubleVar()
        self.RL_var = tk.DoubleVar()
        self.waveform_var = tk.StringVar()

        # Create and place input labels and entry widgets
        entries = [
            ("Vo:", self.Vo_var),
            ("t1:", self.t1_var),
            ("t2:", self.t2_var),
            ("L:", self.L_var),
            ("z:", self.z_var),
            ("up:", self.up_var),
            ("Ro:", self.Ro_var),
            ("RL:", self.RL_var),
        ]

        for i, (label, var) in enumerate(entries):
            ttk.Label(self.root, text=label).grid(row=i, column=0, padx=10, pady=5)
            ttk.Entry(self.root, textvariable=var).grid(row=i, column=1, padx=10, pady=5)

        # Create a combobox for waveform selection
        ttk.Label(self.root, text="Waveform:").grid(row=i + 1, column=0, padx=10, pady=5)
        waveform_options = ["Quadrada", "Degrau unitário","Triangular", "Senóidal"]
        self.waveform_var.set(waveform_options[0])  # Default value
        ttk.Combobox(self.root, textvariable=self.waveform_var, values=waveform_options, state='readonly').grid(
            row=i + 1, column=1, padx=10, pady=5)

        # Create and place the plot button
        ttk.Button(self.root, text="Plot Waveform", command=self.plot_waveform).grid(row=i + 2, column=0, columnspan=2,
                                                                                     pady=10)

    def plot_waveform(self):
        try:
            Vo = self.Vo_var.get()
            t1 = self.t1_var.get()
            t2 = self.t2_var.get()
            L = self.L_var.get()
            z = self.z_var.get()
            up = self.up_var.get()
            Ro = self.Ro_var.get()
            RL = self.RL_var.get()
            waveform_type = self.waveform_var.get()

            if waveform_type == "Quadrada":
                t, v = generate_square_waveform(Vo, t1, t2, L, z, up, Ro, RL)
            elif waveform_type == "Degrau unitário":
                t, v = generate_unit_step_waveform(Vo, t1, t2, L, z, up, Ro, RL)
            elif waveform_type == "Triangular":
                t, v = generate_triangular_waveform(Vo, t1, t2, L, z, up, Ro, RL)
            elif waveform_type == "Senóidal":
                t, v = generate_sine_waveform(Vo, t1, t2, L, z, up, Ro, RL)


            else:
                # Handle additional waveform types if needed
                pass

            # Plot the waveform
            plt.plot(t, v)
            plt.xlabel('tempo (ns)')
            plt.ylabel('tensão')
            plt.axis([0, 2 * max(t), -Vo, Vo])
            plt.grid(True)
            plt.show()

        except Exception as e:
            messagebox.showerror("Error", f"Error: {e}")


if __name__ == "__main__":
    root = tk.Tk()
    app = WaveformGeneratorApp(root)
    root.mainloop()
