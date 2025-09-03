

####################################################

#Autor: Thales Marques Medeiros

####################################################

import tkinter as tk
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from functools import partial
from antenas import plot_wave_pattern_even_m0, plot_wave_pattern_even_m2, plot_wave_pattern_odd, plot_wr30_cutoff_frequencies

class WavePatternApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Terceira unidade")
        self.root['padx'] = 20
        self.root['pady'] = 20

        # Create buttons
        buttons = [
            ("Matlab 7.3 modo:0", plot_wave_pattern_even_m0),
            ("Matlab 7.3 modo:1 (ímpar)", plot_wave_pattern_odd),
            ("Matlab 7.3 modo:2", plot_wave_pattern_even_m2),
            ("Frequência de corte para WR30 ", plot_wr30_cutoff_frequencies),
        ]

        # Create and layout buttons
        for text, command in buttons:
            button = ttk.Button(root, text=text, command=partial(self.plot_function, command))
            button.pack(pady=5)

    def plot_function(self, func):
        # Call the selected function
        func()


def executar():
    root = tk.Tk()
    app = WavePatternApp(root)
    root.mainloop()

