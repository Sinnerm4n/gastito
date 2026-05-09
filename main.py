import tkinter as tk
from tkinter import messagebox
import json
from graficos import mostrar_grafico

# =========================
# VARIABLES GLOBALES
# =========================

gastos = []
ingresos = []

# =========================
# FUNCIONES ARCHIVOS
# =========================

def cargar_datos():
    global gastos, ingresos

    try:
        with open("data.json", "r") as archivo:
            datos = json.load(archivo)
            gastos = datos["gastos"]
            ingresos = datos["ingresos"]
    except:
        gastos = []
        ingresos = []

def guardar_datos():
    datos = {
        "gastos": gastos,
        "ingresos": ingresos
    }

    with open("data.json", "w") as archivo:
        json.dump(datos, archivo, indent=4)

# =========================
# FUNCIONES PRINCIPALES
# =========================

def registrar_gasto():
    nombre = entry_nombre.get()
    monto = entry_monto.get()
    categoria = entry_categoria.get()

    if nombre == "" or monto == "" or categoria == "":
        messagebox.showerror("Error", "Complete todos los campos")
        return

    try:
        monto = float(monto)
    except:
        messagebox.showerror("Error", "Monto inválido")
        return

    gasto = {
        "nombre": nombre,
        "monto": monto,
        "categoria": categoria
    }

    gastos.append(gasto)

    guardar_datos()

    messagebox.showinfo("Éxito", "Gasto registrado correctamente")

    limpiar_campos()

def registrar_ingreso():
    monto = entry_ingreso.get()

    if monto == "":
        messagebox.showerror("Error", "Ingrese un monto")
        return

    try:
        monto = float(monto)
    except:
        messagebox.showerror("Error", "Monto inválido")
        return

    ingresos.append(monto)

    guardar_datos()

    messagebox.showinfo("Éxito", "Ingreso registrado correctamente")

    entry_ingreso.delete(0, tk.END)

def ver_resumen():
    total_gastos = sum(g["monto"] for g in gastos)
    total_ingresos = sum(ingresos)

    saldo = total_ingresos - total_gastos

    resumen = f"""
TOTAL INGRESOS: Bs. {total_ingresos:.2f}
TOTAL GASTOS: Bs. {total_gastos:.2f}
SALDO DISPONIBLE: Bs. {saldo:.2f}
"""

    messagebox.showinfo("Resumen financiero", resumen)

def mostrar_historial():
    ventana = tk.Toplevel(root)
    ventana.title("Historial")
    ventana.geometry("500x400")
    ventana.config(bg="#1e1e1e")

    texto = tk.Text(
        ventana,
        bg="#2c2c2c",
        fg="white",
        font=("Arial", 11)
    )

    texto.pack(fill="both", expand=True, padx=10, pady=10)

    if len(gastos) == 0:
        texto.insert(tk.END, "No existen gastos registrados")
    else:
        for i, gasto in enumerate(gastos, start=1):
            texto.insert(
                tk.END,
                f"{i}. {gasto['nombre']} | Bs. {gasto['monto']} | {gasto['categoria']}\n"
            )

def limpiar_campos():
    entry_nombre.delete(0, tk.END)
    entry_monto.delete(0, tk.END)
    entry_categoria.delete(0, tk.END)

# =========================
# VENTANA PRINCIPAL
# =========================

root = tk.Tk()
root.title("Sistema de Control de Gastos")
root.geometry("500x650")
root.config(bg="#121212")

cargar_datos()

# =========================
# TITULO
# =========================

titulo = tk.Label(
    root,
    text="CONTROL DE GASTOS PERSONALES",
    bg="#121212",
    fg="#4CC9F0",
    font=("Arial", 18, "bold")
)

titulo.pack(pady=20)

# =========================
# FRAME GASTOS
# =========================

frame_gastos = tk.Frame(
    root,
    bg="#1e1e1e",
    padx=20,
    pady=20
)

frame_gastos.pack(padx=20, pady=10, fill="x")

# Nombre gasto

tk.Label(
    frame_gastos,
    text="Nombre del gasto",
    bg="#1e1e1e",
    fg="white"
).pack(anchor="w")

entry_nombre = tk.Entry(frame_gastos, font=("Arial", 11))
entry_nombre.pack(fill="x", pady=5)

# Monto

tk.Label(
    frame_gastos,
    text="Monto",
    bg="#1e1e1e",
    fg="white"
).pack(anchor="w")

entry_monto = tk.Entry(frame_gastos, font=("Arial", 11))
entry_monto.pack(fill="x", pady=5)

# Categoria

tk.Label(
    frame_gastos,
    text="Categoría",
    bg="#1e1e1e",
    fg="white"
).pack(anchor="w")

entry_categoria = tk.Entry(frame_gastos, font=("Arial", 11))
entry_categoria.pack(fill="x", pady=5)

# BOTON GASTO (CORREGIDO)

btn_gasto = tk.Button(
    frame_gastos,
    text="Registrar gasto",
    bg="#F72585",
    fg="white",
    font=("Arial", 11, "bold"),
    command=registrar_gasto
)

btn_gasto.pack(pady=10, fill="x")

# =========================
# FRAME INGRESOS
# =========================

frame_ingreso = tk.Frame(
    root,
    bg="#1e1e1e",
    padx=20,
    pady=20
)

frame_ingreso.pack(padx=20, pady=10, fill="x")

tk.Label(
    frame_ingreso,
    text="Ingreso",
    bg="#1e1e1e",
    fg="white"
).pack(anchor="w")

entry_ingreso = tk.Entry(frame_ingreso, font=("Arial", 11))
entry_ingreso.pack(fill="x", pady=5)

btn_ingreso = tk.Button(
    frame_ingreso,
    text="Registrar ingreso",
    bg="#4361EE",
    fg="white",
    font=("Arial", 11, "bold"),
    command=registrar_ingreso
)

btn_ingreso.pack(pady=10, fill="x")

# =========================
# BOTONES EXTRA
# =========================

frame_botones = tk.Frame(root, bg="#121212")
frame_botones.pack(pady=20)

btn_resumen = tk.Button(
    frame_botones,
    text="Ver resumen",
    width=20,
    bg="#4CC9F0",
    command=ver_resumen
)

btn_resumen.grid(row=0, column=0, padx=10, pady=10)

btn_historial = tk.Button(
    frame_botones,
    text="Ver historial",
    width=20,
    bg="#7209B7",
    fg="white",
    command=mostrar_historial
)

btn_historial.grid(row=1, column=0, padx=10, pady=10)

btn_grafico = tk.Button(
    frame_botones,
    text="Mostrar gráfico",
    width=20,
    bg="#06D6A0",
    command=lambda: mostrar_grafico(gastos)
)

btn_grafico.grid(row=2, column=0, padx=10, pady=10)

# =========================
# EJECUTAR
# =========================

root.mainloop()