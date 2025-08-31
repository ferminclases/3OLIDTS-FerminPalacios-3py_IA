import tkinter as tk
from tkinter import messagebox

def calcular():
    try:
        if tbcel.get():
            ce = float(tbcel.get())
            fa = (ce * 9/5) + 32
            ke = ce + 273.15
        elif tbfar.get():
            fa = float(tbfar.get())
            ce = (fa - 32) * 5/9
            ke = ce + 273.15
        elif tbkel.get():
            ke = float(tbkel.get())
            ce = ke - 273.15
            fa = (ce * 9/5) + 32
        else:
            messagebox.showwarning(title="Advertencia", message="Por favor, ingresa un valor en uno de los campos.")
            return

        tbcel.delete(0, tk.END)
        tbcel.insert(0, f"{round(ce, 2)}")

        tbfar.delete(0, tk.END)
        tbfar.insert(0, f"{round(fa, 2)}")

        tbkel.delete(0, tk.END)
        tbkel.insert(0, f"{round(ke, 2)}")

    except ValueError:
        messagebox.showerror(title="Error", message="Por favor, ingresa un número válido.")

def limpiar():
    tbcel.delete(0, tk.END)
    tbfar.delete(0, tk.END)
    tbkel.delete(0, tk.END)
    messagebox.showinfo("Limpiando", "Se han borrado los valores.")

# 🪟 Ventana principal
ventana = tk.Tk()
ventana.title("🌡️ Conversor de Temperatura")
ventana.configure(bg="#f0f0f0")
ventana.resizable(False, False)

# 🔖 Etiquetas
labels = ["Celsius (°C):", "Fahrenheit (°F):", "Kelvin (K):"]
for i, text in enumerate(labels):
    tk.Label(ventana, text=text, font=("Arial", 12), bg="#f0f0f0").grid(row=i, column=0, padx=10, pady=10, sticky="e")

# 🧾 Entradas
tbcel = tk.Entry(ventana, font=("Arial", 12))
tbfar = tk.Entry(ventana, font=("Arial", 12))
tbkel = tk.Entry(ventana, font=("Arial", 12))
tbcel.grid(row=0, column=1, padx=10, pady=10)
tbfar.grid(row=1, column=1, padx=10, pady=10)
tbkel.grid(row=2, column=1, padx=10, pady=10)

# 🔘 Botones
botones = [
    ("Calcular", calcular),
    ("Limpiar", limpiar),
    ("Salir", ventana.quit)
]

for i, (text, cmd) in enumerate(botones):
    tk.Button(ventana, text=text, command=cmd, font=("Arial", 11), bg="#d0e0ff").grid(row=3+i//2, column=i%2, padx=10, pady=10)

ventana.mainloop()



