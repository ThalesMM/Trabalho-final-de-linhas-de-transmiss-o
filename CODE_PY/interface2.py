

####################################################

#Autor: Thales Marques Medeiros

####################################################

import tkinter as tk
from tkinter import ttk
import und_2
from und_2 import casamento_quarto_de_onda,casamento_trecho_de_linha,toco_simples_paralelo,toco_simples_serie,casamento_toco_duplo
from transientes  import WaveformGeneratorApp
import cmath, math
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
# Global variables
combo_toco_type = None
entry_d = None
entry_ZL = None
entry_YL = None
entry_Z0 = None
entry_f = None
entry_b = 0.0
calculate_button = None
result_label = None
termination_var = None
combo_termination = None  # Declare combo_termination globally


def calculate_toco():
    global combo_toco_type, entry_d, entry_b, entry_ZL, entry_YL, entry_Z0, entry_f, calculate_button, result_label, combo_termination


    termination_var = combo_termination.get()

    try:
        toco_type = combo_toco_type.get()

        if toco_type == 'Toco Simples paralelo':
            ZL = complex(entry_ZL.get().replace('j', 'J'))  # Replace 'j' with 'J' for Python complex format
            Z0 = float(entry_Z0.get())
            f = float(entry_f.get())
            # Check if a termination option is selected
            if combo_termination.get() or toco_simples_paralelo(ZL, Z0, f,
                                                                termination_option) == 'A carga está casada.':
                termination_option = combo_termination.get()
                result_text = toco_simples_paralelo(ZL, Z0, f, termination_option)
                result_label.config(text=result_text)
            else:
                result_label.config(text='Por favor, escolha a terminação.')

        if toco_type == 'Toco Simples série':
            Z0 = float(entry_Z0.get())
            f = float(entry_f.get())
            YL = complex(entry_YL.get().replace('j', 'J'))
            # Check if a termination option is selected
            if combo_termination.get() or toco_simples_paralelo(YL, Z0, f, termination_option)=='A carga está casada.':
                termination_option = combo_termination.get()
                result_text = toco_simples_paralelo(YL, Z0, f, termination_option)
                result_label.config(text=result_text)
            else:
                result_label.config(text='Por favor, escolha a terminação.')


        elif toco_type == 'Toco Duplo':
            Z0 = float(entry_Z0.get())
            f = float(entry_f.get())
            YL = complex(entry_YL.get().replace('j', 'J'))
            d = float(entry_d.get())
            if combo_termination.get() or casamento_toco_duplo(YL, Z0, f, termination_option) == 'A carga está casada.':
                # Call the casamento_toco_duplo function
                result_text = casamento_toco_duplo(YL, Z0, f, d, termination_option)
                result_label.config(text=result_text)
            else:
                result_label.config(text='Por favor, escolha a terminação.')

        elif toco_type == 'Quarto de onda':
            ZL = complex(entry_ZL.get().replace('j', 'J'))  # Replace 'j' with 'J' for Python complex format
            Z0 = float(entry_Z0.get())
            result_text = casamento_quarto_de_onda(Z0, ZL)  # Fix here
            result_label.config(text=result_text)

        elif toco_type == 'Trecho de linha':
            ZL = complex(entry_ZL.get().replace('j', 'J'))  # Replace 'j' with 'J' for Python complex format
            Z0 = float(entry_Z0.get())
            b = float(entry_b)
            # Add your trecho de linha calculations here
            result_text = casamento_trecho_de_linha(Z0, ZL, b)  # Fix here
            result_label.config(text=result_text)

    except ValueError:
        result_label.config(text='Por favor, insira valores numéricos válidos.')



def open_und2_window():
    # Create a new window
    second_window = tk.Toplevel()
    second_window.title("Segunda unidade")

    # Create buttons for the second window
    button_casamento = tk.Button(second_window, text="Casamento de impedância", command=casamento_window)
    button_transiente = tk.Button(second_window, text="Transiente", command=open_waveform_generator)

    # Pack buttons onto the second window
    button_casamento.pack(pady=20)
    button_transiente.pack(pady=20)

def open_waveform_generator():
    waveform_window = tk.Toplevel()
    app = WaveformGeneratorApp(waveform_window)

# global combo_toco_type, entry_d, entry_YL, entry_ZL, entry_Z0, entry_f, calculate_button, result_label, combo_termination
def casamento_window():
    global combo_toco_type, entry_d, entry_YL, entry_ZL, entry_Z0, entry_f, calculate_button, result_label, combo_termination
    def update_ui(*args):
        # Get the selected toco type
        selected_toco_type = combo_toco_type.get()

        # Hide all entry fields
        entry_YL.grid_forget()
        entry_ZL.grid_forget()
        entry_b.grid_forget()
        entry_Z0.grid_forget()
        entry_f.grid_forget()
        entry_d.grid_forget()

        # Show entry fields based on the selected toco type
        if selected_toco_type == 'Toco Simples paralelo':
            entry_ZL.grid(column=1, row=4, sticky=tk.W)
            entry_Z0.grid(column=1, row=5, sticky=tk.W)
            entry_f.grid(column=1, row=6, sticky=tk.W)
        elif selected_toco_type == 'Toco Simples série':
            entry_YL.grid(column=1, row=3, sticky=tk.W)
            entry_Z0.grid(column=1, row=5, sticky=tk.W)
            entry_f.grid(column=1, row=6, sticky=tk.W)
        elif selected_toco_type == 'Quarto de onda':
            entry_ZL.grid(column=1, row=4, sticky=tk.W)
            entry_Z0.grid(column=1, row=5, sticky=tk.W)
        elif selected_toco_type == 'Trecho de linha':
            entry_ZL.grid(column=1, row=4, sticky=tk.W)
            entry_Z0.grid(column=1, row=5, sticky=tk.W)
            entry_b.grid(column=1, row=1, sticky=tk.W)
        elif selected_toco_type == 'Toco Duplo':
            entry_YL.grid(column=1, row=3, sticky=tk.W)
            entry_Z0.grid(column=1, row=5, sticky=tk.W)
            entry_f.grid(column=1, row=6, sticky=tk.W)
            entry_d.grid(column=1, row=2, sticky=tk.W)

    # Create the main window
    root = tk.Tk()
    root.title('Calculadora de casamento de impedâncias')

    # Frame for Toco inputs
    frame_toco = ttk.Frame(root, padding=(10, 10, 10, 10))
    frame_toco.grid(column=0, row=0, sticky=(tk.W, tk.E, tk.N, tk.S))

    ttk.Label(frame_toco, text='Escolha o tipo de Toco:').grid(column=0, row=0, pady=10, sticky=tk.W)
    toco_types = ['Toco Simples paralelo', 'Toco Simples série', 'Toco Duplo', 'Quarto de onda', 'Trecho de linha']
    combo_toco_type = ttk.Combobox(frame_toco, values=toco_types, state='readonly')
    combo_toco_type.set(toco_types[0])  # Default value
    combo_toco_type.grid(column=1, row=0, sticky=tk.W)
    combo_toco_type.bind("<<ComboboxSelected>>", update_ui)

    ttk.Label(frame_toco, text='Beta:').grid(column=0, row=1, sticky=tk.W)
    entry_b = ttk.Entry(frame_toco)
    entry_b.grid(column=1, row=1, sticky=tk.W)

    ttk.Label(frame_toco, text='Distância (d) entre os tocos (comprimentos de onda):').grid(column=0, row=2, sticky=tk.W)
    entry_d = ttk.Entry(frame_toco)
    entry_d.grid(column=1, row=2, sticky=tk.W)

    ttk.Label(frame_toco, text='Adamitância da carga (YL) em S ou mhos: ').grid(column=0, row=3, sticky=tk.W)
    entry_YL = ttk.Entry(frame_toco)
    entry_YL.grid(column=1, row=3, sticky=tk.W)

    ttk.Label(frame_toco, text='Impedância de carga (ZL) em ohms:').grid(column=0, row=4, sticky=tk.W)
    entry_ZL = ttk.Entry(frame_toco)
    entry_ZL.grid(column=1, row=4, sticky=tk.W)

    ttk.Label(frame_toco, text='Impedância característica (Z0) em ohms:').grid(column=0, row=5, sticky=tk.W)
    entry_Z0 = ttk.Entry(frame_toco)
    entry_Z0.grid(column=1, row=5, sticky=tk.W)

    ttk.Label(frame_toco, text='Frequência de operação (f) em Hz:').grid(column=0, row=6, sticky=tk.W)
    entry_f = ttk.Entry(frame_toco)
    entry_f.grid(column=1, row=6, sticky=tk.W)

    # Dropdown list for termination options
    ttk.Label(frame_toco, text='Escolha a terminação do toco:').grid(column=0, row=7, sticky=tk.W)
    termination_options = ['Curto Circuito', 'Circuito Aberto']
    combo_termination = ttk.Combobox(frame_toco, values=termination_options, state='readonly')
    combo_termination.set(termination_options[0])  # Default value
    combo_termination.grid(column=1, row=7, sticky=tk.W)

    # Create and place calculate button
    calculate_button = ttk.Button(frame_toco, text='Calcular', command=calculate_toco)
    calculate_button.grid(column=0, row=8, columnspan=2, pady=10)

    # Create and place result label
    result_label = ttk.Label(frame_toco, text='')
    result_label.grid(column=0, row=9, columnspan=2, pady=10)

    # Set initial UI state based on the default toco type
    update_ui()

    # Run the main loop
    root.mainloop()


def transiente_window():
    root = tk.Tk()
    root.title("Transmission Line Calculator")

    # Variables for entries
    z0_label = tk.Label(root, text="Z0 (ohms):")
    z0_entry = tk.Entry(root)

    zs_label = tk.Label(root, text="Zs (ohms):")
    zs_entry = tk.Entry(root)

    zl_label = tk.Label(root, text="ZL (ohms):")
    zl_entry = tk.Entry(root)

    voltage_label = tk.Label(root, text="Voltage:")
    voltage_entry = tk.Entry(root)

    length_label = tk.Label(root, text="Comprimento da linha:")
    length_entry = tk.Entry(root)

    position_label = tk.Label(root, text="Posição medida:")
    position_entry = tk.Entry(root)

    # Combobox for wave options
    wave_options_label = tk.Label(root, text="Tipo de Onda:")
    wave_options = ttk.Combobox(root, values=["Rampa crescente", "Rampa decrescente", "Senóide", "Quadrada"])
    wave_options.set("Rampa crescente")

    # Button to calculate and plot
    calculate_button = tk.Button(root, text="Calcular", command=lambda: calculate_callback(
        z0_entry.get(), zs_entry.get(), zl_entry.get(), wave_options.get(),
        voltage_entry.get(), length_entry.get(), position_entry.get()
    ))

    # Pack UI elements
    z0_label.pack(pady=5)
    z0_entry.pack(pady=5)

    zs_label.pack(pady=5)
    zs_entry.pack(pady=5)

    zl_label.pack(pady=5)
    zl_entry.pack(pady=5)

    wave_options_label.pack(pady=5)
    wave_options.pack(pady=5)

    voltage_label.pack(pady=5)
    voltage_entry.pack(pady=5)

    length_label.pack(pady=5)
    length_entry.pack(pady=5)

    position_label.pack(pady=5)
    position_entry.pack(pady=5)

    calculate_button.pack(pady=10)

    # Function to be called when "Calcular" button is pressed
    def calculate_callback(z0, zs, zl, wave_type, voltage, length, position):
        calculate_and_plot(z0, zs, zl, wave_type, voltage, length, position)

    root.mainloop()



