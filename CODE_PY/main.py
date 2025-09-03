

####################################################

#Autor: Thales Marques Medeiros

####################################################

import tkinter as tk
from interface1 import open_und1_window
from interface2 import open_und2_window
from interface3 import executar

def button_click(unit):
    print(f"{unit} clicked")

# Create the main window
window = tk.Tk()
window.title("Menu principal")

# Set padding for the entire window
window.geometry("400x300")  # Set an initial size
window['padx'] = 20
window['pady'] = 20

# Create buttons with a larger font and padding
button1 = tk.Button(window, text="Primeira unidade", command=open_und1_window, height=2, width=20)
button2 = tk.Button(window, text="Segundo unidade", command=open_und2_window, height=2, width=20)
button3 = tk.Button(window, text="Terceira unidade", command=executar, height=2, width=20)

# Pack buttons onto the window with padding
button1.pack(pady=10, padx=10)
button2.pack(pady=10, padx=10)
button3.pack(pady=10, padx=10)

# Start the main event loop
window.mainloop()
