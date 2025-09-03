

####################################################

#Autor: Thales Marques Medeiros

####################################################

from math import pi
from PIL import Image, ImageTk
import tkinter as tk
from tkinter import ttk
from linhas_material import R_distrbuido_coaxial, L_distrbuido_coaxial, G_distrbuido_coaxial, C_distrbuido_coaxial
from linhas_material import R_distrbuido_gemeo, L_distrbuido_gemeo, G_distrbuido_gemeo, C_distrbuido_gemeo
from linhas_material import R_distrbuido_microfita, L_distrbuido_microfita, G_distrbuido_microfita, C_distrbuido_microfita
from linhas_material import ROTE, Γ_L, Zin_com_perdas,Zin_sem_perdas,Γ_s
from linhas_material import Z0_característica_sem_distorção,Z0_característica,Z0_característica_poucas_perdas,Z0_característica_sem_perdas,γ,γ_sem_perdas,γ_sem_distorção,α,α_sem_perdas,β,β_sem_perdas
def open_und1_window():
    # Create a new window
    second_window = tk.Toplevel()
    second_window.title("Primeira unidade")

    # Set padding for the entire window
    second_window['padx'] = 20
    second_window['pady'] = 20

    # Create buttons for the second window with padding
    button_distributed_parameters = tk.Button(second_window, text="Parâmetros distribuídos", command=open_parameters_window, width=25)
    button_input_impedance = tk.Button(second_window, text="Impedância de entrada e ROTE", command=open_ROTE_Z, width=25)
    button_rote = tk.Button(second_window, text="Constantes", command=open_transmission_line_window, width=25)

    # Pack buttons onto the second window with padding
    button_distributed_parameters.pack(pady=10)
    button_input_impedance.pack(pady=10)
    button_rote.pack(pady=10)



def open_parameters_window():
    # Create a new window for parameters
    parameters_window = tk.Toplevel()
    parameters_window.title("Parâmetros Distribuídos")

    # Load your image
    img_path = 'img/linhas_imga.jpg'
    img = Image.open(img_path)
    img = img.resize((300, 300))  # Resize the image if needed
    img = ImageTk.PhotoImage(img)

    # Create a label to display the image
    image_label = tk.Label(parameters_window)
    image_label.grid(row=12, column=0, columnspan=3, padx=10, pady=5)

    # Set the image to the label
    image_label.img = img
    image_label.configure(image=img)


    # Create labels and entry widgets
    labels = ["a ou h (mm)", "b, d ou w (mm)", "μ", "ε", "σc", "σd", "f (Hz)"]
    entries = {}

    for label_text in labels:
        label = tk.Label(parameters_window, text=label_text)
        label.grid(row=labels.index(label_text), column=0, padx=10, pady=5)

        if label_text in ["a ou h (mm)", "b, d ou w (mm)", "σc", "σd", "f (Hz)"]:
            # For a, b ou d, σ, and f, create regular entry widgets
            entry = tk.Entry(parameters_window)
            entry.grid(row=labels.index(label_text), column=1, padx=10, pady=5)

        elif label_text in ["μ"]:
            # For mi, create an entry and a combobox with predefined values
            entry = tk.Entry(parameters_window)
            entry.grid(row=labels.index(label_text), column=1, padx=10, pady=5)
            options1 = ttk.Combobox(parameters_window, values=["μ", "μr"])
            options1.grid(row=labels.index(label_text), column=2, padx=10, pady=5)
        elif label_text == "ε":
            # For ε, create an entry and a combobox with predefined values
            entry = tk.Entry(parameters_window)
            entry.grid(row=labels.index(label_text), column=1, padx=10, pady=5)
            options2 = ttk.Combobox(parameters_window, values=["ε", "εr"])
            options2.grid(row=labels.index(label_text), column=2, padx=10, pady=5)
        entries[label_text] = entry

    # Create selection lists
    selection_labels = ["Tipo de linha", "Parâmetros"]
    selection_values = {"Tipo de linha": ["Coaxial", "Gêmeo", "Microfita"],
                        "Parâmetros": ["R'", "L'", "G'", "C'", "Todos"]}
    selections = {}

    for label_text in selection_labels:
        label = tk.Label(parameters_window, text=label_text)
        label.grid(row=len(labels) + selection_labels.index(label_text), column=0, padx=10, pady=5)
        selection = ttk.Combobox(parameters_window, values=selection_values[label_text])
        selection.grid(row=len(labels) + selection_labels.index(label_text), column=1, padx=10, pady=5)
        selections[label_text] = selection
        # Create a label to display the calculated parameters
        result_label = tk.Label(parameters_window, text="")
        result_label.grid(row=len(labels) + len(selection_labels) + 1, columnspan=2, pady=10)

        # Create a function to handle different calculations based on the selected option
        def calculate_parameters():
            values = {label: float(entry.get()) for label, entry in entries.items()}
            tipo_de_linha = selections["Tipo de linha"].get()
            parametro = selections["Parâmetros"].get()

            if tipo_de_linha == "Coaxial":
                if options1 == "μ":
                    mi = values["μ"]
                else:
                    mi = (4e-7) * pi * values["μ"]

                if options2 == "ε":
                    epslon = values["ε"]
                else:
                    epslon = (8.854e-12) * values["ε"]

                # Call functions specific to the "Coaxial" option
                result_R = R_distrbuido_coaxial(values["a ou h (mm)"]*pow(10,-3), values["b, d ou w (mm)"]*pow(10,-3), mi, values["f (Hz)"], values["σc"])
                result_L = L_distrbuido_coaxial(values["a ou h (mm)"]*pow(10,-3), values["b, d ou w (mm)"]*pow(10,-3), mi)
                result_G = G_distrbuido_coaxial(values["a ou h (mm)"]*pow(10,-3), values["b, d ou w (mm)"]*pow(10,-3), values["σd"])
                result_C = C_distrbuido_coaxial(values["a ou h (mm)"]*pow(10,-3), values["b, d ou w (mm)"]*pow(10,-3), epslon)

                # Display the calculated parameters on the window
                if parametro == "R'":
                    result_label.config(text=f"R' = {result_R} Ohm/m\n")
                elif parametro == "L'":
                    result_label.config(text=f"L' = {result_L} H/m\n")
                elif parametro == "G'":
                    result_label.config(text=f"G' = {result_G} S/m\n")
                elif parametro == "C'":
                    result_label.config(text=f"C' = {result_C} F/m\n")
                else:
                    result_label.config(text=f"R' = {result_R} Ohm/m\n"
                                             f"L: {result_L} H/m\n"
                                             f"G: {result_G} S/m\n"
                                             f"C: {result_C} F/m")
            elif tipo_de_linha == "Gêmeo":

                if options1 == "μ":
                    mi = values["μ"]
                else:
                    mi = (4e-7) * pi * values["μ"]

                if options2 == "ε":
                    epslon = values["ε"]
                else:
                    epslon = (8.854e-12) * values["ε"]

                # Call functions specific to the "Gêmeo" option
                result_R = R_distrbuido_gemeo(values["a ou h (mm)"]*pow(10,-3), mi, values["f (Hz)"], values["σc"])
                result_L = L_distrbuido_gemeo(values["a ou h (mm)"]*pow(10,-3), values["b, d ou w (mm)"]*pow(10,-3), mi)
                result_G = G_distrbuido_gemeo(values["a ou h (mm)"]*pow(10,-3), values["b, d ou w (mm)"]*pow(10,-3), values["σd"])
                result_C = C_distrbuido_gemeo(values["a ou h (mm)"]*pow(10,-3), values["b, d ou w (mm)"]*pow(10,-3), epslon)

                # Display the calculated parameters on the window
                if parametro == "R'":
                    result_label.config(text=f"R' = {result_R} Ohm/m\n")
                elif parametro == "L'":
                    result_label.config(text=f"L' = {result_L} H/m\n")
                elif parametro == "G'":
                    result_label.config(text=f"G' = {result_G} S/m\n")
                elif parametro == "C'":
                    result_label.config(text=f"C' = {result_C} F/m\n")
                else:
                    result_label.config(text=f"R' = {result_R} Ohm/m\n"
                                             f"L = {result_L} H/m\n"
                                             f"G = {result_G} S/m\n"
                                             f"C = {result_C} F/m")
            elif tipo_de_linha == "Microfita":

                if options1 == "μ":
                    mi = values["μ"]
                else:
                    mi = (4e-7) * pi * values["μ"]

                if options2 == "ε":
                    epslon = values["ε"]
                else:
                    epslon = (8.854e-12) * values["ε"]

                # Call functions specific to the "Microfita" option
                result_R = R_distrbuido_microfita(values["a ou h (mm)"]*pow(10,-3), mi, values["f (Hz)"], values["σc"])
                result_L = L_distrbuido_microfita(values["a ou h (mm)"]*pow(10,-3), values["b, d ou w (mm)"]*pow(10,-3), mi)
                result_G = G_distrbuido_microfita(values["a ou h (mm)"]*pow(10,-3), values["b, d ou w (mm)"]*pow(10,-3), values["σd"])
                result_C = C_distrbuido_microfita(values["a ou h (mm)"]*pow(10,-3), values["b, d ou w (mm)"]*pow(10,-3), epslon)

                # Display the calculated parameters on the window
                if parametro == "R'":
                    result_label.config(text=f"R' = {result_R} Ohm/m\n")
                elif parametro == "L'":
                    result_label.config(text=f"L' = {result_L} H/m\n")
                elif parametro == "G'":
                    result_label.config(text=f"G' = {result_G} S/m\n")
                elif parametro == "C'":
                    result_label.config(text=f"C' = {result_C} F/m\n")
                else:
                    result_label.config(text=f"R' = {result_R} Ohm/m\n"
                                             f"L = {result_L} H/m\n"
                                             f"G = {result_G} S/m\n"
                                             f"C = {result_C} F/m")

        # Create a button to perform calculations based on the selected option
        calculate_button = tk.Button(parameters_window, text="Calculate Parameters", command=calculate_parameters)
        calculate_button.grid(row=len(labels) + len(selection_labels), columnspan=2, pady=10)


def calculate_result(function_options, selections, entries, labels, result_label):
    selected_function = function_options.get()

    if selected_function == "Γ_L":
        # Γ_L function expects Z and Zl
        entry_values = [float(entries["Z0:"].get()), float(entries["Zl:"].get())]
        result = f' Γ_L = {Γ_L(entry_values[0], entry_values[1])}'
        result_label.config(text=f"Result: {result}")

    elif selected_function == "Γ_s" or selected_function == "Γ_S":
        # Γ_L function expects Z and Zl
        entry_values = [float(entries["Z0:"].get()), float(entries["Zl:"].get())]
        result = f' Γ_s = {Γ_s(entry_values[0], entry_values[1])}'
        result_label.config(text=f"Result: {result}")

    elif selected_function == "ROTE":
        # ROTE function expects Z0 and Z_fronteira
        entry_values = [float(entries["Z0:"].get()), float(entries["Zl:"].get())]
        result = f' ROTE = {ROTE(entry_values[0], entry_values[1])}'
        result_label.config(text=f"Result: {result}")

    elif selected_function == "Zin" and selections["Perdas"].get() == "Com perdas":
        # Zin_com_perdas function expects Z0, Zl, γ, and l
        entry_values = [float(entries["Z0:"].get()), float(entries["Zl:"].get()),
                        float(entries["γ:"].get()), float(entries["Comprimento da linha (l):"].get())]
        result = f' Zin = {Zin_com_perdas(*entry_values)} Ω'
        result_label.config(text=f"Result: {result}")

    elif selected_function == "Zin" and selections["Perdas"].get() == "Sem perdas":
        # Zin_sem_perdas function expects Z0, Zl, β, and l
        entry_values = [float(entries["Z0:"].get()), float(entries["Zl:"].get()),
                        float(entries["β:"].get()), float(entries["Comprimento da linha (l):"].get())]
        result = f' Zin = {Zin_sem_perdas(*entry_values)} Ω'
        result_label.config(text=f"Result: {result}")

    else:
        # For other functions, use the default labels Z0 and Zl
        entry_values = [float(entries["Z0:"].get()), float(entries["Zl:"].get())]

def open_ROTE_Z():
    window = tk.Toplevel()
    window.title("ROTE e Impedância")

    labels = ["Z0:", "Zl:", "Zs:", "γ:", "β:","Comprimento da linha (l):"]

    entries = {}

    for label_text in labels:
        label_widget = tk.Label(window, text=label_text)
        label_widget.grid(row=labels.index(label_text), column=0, padx=10, pady=5)
        entry = tk.Entry(window)
        entry.grid(row=labels.index(label_text), column=1, padx=10, pady=5)
        entries[label_text] = entry

    # Create selection lists
    selection_labels = ["Constantes de linha", "Perdas"]
    selection_values = {"Constantes de linha": ["Γ_L","Γ_s", "Zin", "ROTE"],
                        "Perdas": ["Com perdas", "Sem perdas"]}
    selections = {}

    for label_text in selection_labels:
        label = tk.Label(window, text=label_text)
        label.grid(row=len(labels) + selection_labels.index(label_text), column=0, padx=10, pady=5)
        selection = ttk.Combobox(window, values=selection_values[label_text])
        selection.grid(row=len(labels) + selection_labels.index(label_text), column=1, padx=10, pady=5)
        selections[label_text] = selection

    # Create a label to display the calculated parameters
    result_label = tk.Label(window, text="")
    result_label.grid(row=len(labels) + len(selection_labels) + 1, columnspan=2, pady=10)


    calcular_button = tk.Button(window, text="Calcular", command=lambda: calculate_result(
    selections["Constantes de linha"], selections, entries, labels, result_label))

    calcular_button.grid(row=len(labels) + len(selection_labels) + 2, columnspan=2, pady=10)


def calculate_result2(function_options, loss_model_option, entries, labels, result_label):
    selected_function = function_options.get()

    loss_model = loss_model_option.get() if loss_model_option else None

    # Extract values from entry widgets
    entry_values = {label: float(entry.get()) for label, entry in entries.items()}

    # Perform calculations based on the selected function and loss model
    result = None

    if selected_function == "Z0":
        if loss_model == "Poucas perdas":
            result = Z0_característica_poucas_perdas(entry_values["L"], entry_values["C"], entry_values["R"],
                                                     entry_values["G"], entry_values["w"])
        elif loss_model == "Sem perdas":
            result = Z0_característica_sem_perdas(entry_values["L"], entry_values["G"])
        elif loss_model == "Sem distorção":
            result = Z0_característica_sem_distorção(entry_values["L"], entry_values["G"])
        elif loss_model == "Forma geral":
            result = Z0_característica(entry_values["L"], entry_values["C"], entry_values["R"],
                                       entry_values["G"], entry_values["w"])
        else:
            # Default case without a specified loss model
            result = Z0_característica_poucas_perdas(entry_values["L"], entry_values["C"], entry_values["R"],
                                                     entry_values["G"], entry_values["w"])

    elif selected_function == "γ":
        if loss_model == "Forma geral":
            result = γ(entry_values["L"], entry_values["C"], entry_values["R"], entry_values["G"], entry_values["w"])
        elif loss_model == "Poucas perdas":
            result = "ERRO: Combinação γ com Poucas perdas.\n  "
        elif loss_model == "Sem perdas":
            result = γ_sem_perdas(entry_values["L"], entry_values["C"], entry_values["w"])
        elif loss_model == "Sem distorção":
            result = γ_sem_distorção(entry_values["L"], entry_values["C"], entry_values["R"], entry_values["G"],
                                     entry_values["w"])
        else:
            # Default case without a specified loss model
            result = γ(entry_values["L"], entry_values["C"], entry_values["R"], entry_values["G"], entry_values["w"])

    elif selected_function == "α":

        if loss_model == "Forma geral":
            result = α(entry_values["R"], entry_values["G"])
        elif loss_model == "Sem perdas":
            result = α_sem_perdas()
        elif loss_model == "Poucas perdas":
            result = "ERRO: Combinação α com Poucas perdas.\n  "

        elif loss_model == "Sem distorção":
            result = "ERRO: Combinação α com Sem distorção.\n  "
        else:
            # Default case without a specified loss model
            result = α(entry_values["R"], entry_values["G"])

    elif selected_function == "β":
        if loss_model == "Forma geral":
            result = β(entry_values["R"], entry_values["G"])
        elif loss_model == "Sem perdas":
            result = β_sem_perdas(entry_values["L"], entry_values["C"], entry_values["w"])
        elif loss_model == "Poucas perdas":
            result = "ERRO: Combinação β com Poucas perdas.\n  "

        elif loss_model == "Sem distorção":
            result = "ERRO: Combinação β com Sem distorção.\n  "
        else:
            # Default case without a specified loss model
            result = β(entry_values["L"], entry_values["C"], entry_values["w"])


    # Display the result on the window
    result_label.config(text=f"Result: {result}")




def open_transmission_line_window():
    window = tk.Toplevel()
    window.title("Transmission Line Parameters")

    # Extract values from entry widgets
    entry_labels = ["Z0", "Zl", "L", "C", "R", "G", "w"]
    entries = {}

    for label_text in entry_labels:
        label_widget = tk.Label(window, text=label_text)
        label_widget.grid(row=entry_labels.index(label_text), column=0, padx=10, pady=5)
        entry = tk.Entry(window)
        entry.grid(row=entry_labels.index(label_text), column=1, padx=10, pady=5)
        entries[label_text] = entry

    # Create a combobox for loss model selection
    loss_model_label = tk.Label(window, text="Tipo de perda:")
    loss_model_label.grid(row=len(entry_labels), column=0, padx=10, pady=5)
    loss_model_options = ttk.Combobox(window, values=["Forma geral", "Poucas perdas", "Sem perdas", "Sem distorção"])
    loss_model_options.grid(row=len(entry_labels), column=1, padx=10, pady=5)

    # Create selection lists
    selection_labels = ["Constantes"]
    selection_values = {"Constantes": ["Z0", "γ", "α", "β"]}
    selections = {}

    for label_text in selection_labels:
        label = tk.Label(window, text=label_text)
        label.grid(row=len(entry_labels) + 1, column=0, padx=10, pady=5)
        selection = ttk.Combobox(window, values=selection_values[label_text])
        selection.grid(row=len(entry_labels) + 1, column=1, padx=10, pady=5)
        selections[label_text] = selection

    # Create a label to display the calculated parameters
    result_label = tk.Label(window, text="")
    result_label.grid(row=len(entry_labels) + 2, columnspan=2, pady=10)

    # Create a button to perform calculations based on the selected option
    calculate_button = tk.Button(window, text="Calculate Parameters",
                                 command=lambda: calculate_result2(selections["Constantes"], loss_model_options,
                                                                   entries, entry_labels, result_label))

    calculate_button.grid(row=len(entry_labels) + 3, columnspan=2, pady=10)
