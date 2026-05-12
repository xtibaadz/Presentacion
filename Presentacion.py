import tkinter as tk
from datetime import datetime

# ==============================
# CONFIGURACIÓN PRINCIPAL
# ==============================

ventana = tk.Tk()
ventana.title("Julián Aguilera | Perfil Profesional")
ventana.geometry("850x600")
ventana.configure(bg="#0a0a0a")
ventana.resizable(False, False)

NEGRO = "#0a0a0a"
NEGRO_TARJETA = "#141414"
FUCSIA = "#d100ff"
FUCSIA_BRILLO = "#ff00ff"
FUCSIA_SUAVE = "#ff66ff"
GRIS = "#aaaaaa"
BLANCO = "#ffffff"

ventana.attributes("-alpha", 0.0)

def fade_in():
    alpha = ventana.attributes("-alpha")
    if alpha < 1:
        ventana.attributes("-alpha", alpha + 0.03)
        ventana.after(20, fade_in)

# ==============================
# TARJETA CENTRAL
# ==============================

card = tk.Frame(ventana, bg=NEGRO_TARJETA)
card.place(relx=0.5, rely=0.5, anchor="center", width=650, height=500)

borde = tk.Frame(card, bg=FUCSIA, height=3)
borde.pack(fill="x")

# ==============================
# NOMBRE
# ==============================

titulo = tk.Label(
    card,
    text="JULIÁN AGUILERA",
    font=("Montserrat", 30, "bold"),
    fg=FUCSIA,
    bg=NEGRO_TARJETA
)
titulo.pack(pady=(30, 0))

# ==============================
# APELLIDO CENTRADO CON GLOW
# ==============================

canvas_glow = tk.Canvas(card, bg=NEGRO_TARJETA, highlightthickness=0, height=70)
canvas_glow.pack(fill="x")

texto_apellido = "T I B A"

glow1 = canvas_glow.create_text(325, 35, text=texto_apellido, font=("Montserrat", 24, "bold"), fill="#5a00a0")
glow2 = canvas_glow.create_text(325, 35, text=texto_apellido, font=("Montserrat", 24, "bold"), fill="#a020f0")
texto_principal = canvas_glow.create_text(325, 35, text=texto_apellido, font=("Montserrat", 24, "bold"), fill=FUCSIA_BRILLO)

brillo = True

def animar_glow():
    global brillo
    if brillo:
        canvas_glow.itemconfig(texto_principal, fill=FUCSIA_SUAVE)
    else:
        canvas_glow.itemconfig(texto_principal, fill=FUCSIA_BRILLO)
    brillo = not brillo
    ventana.after(700, animar_glow)

# ==============================
# SUBTÍTULO
# ==============================

subtitulo = tk.Label(
    card,
    text="Ingeniería en Sistemas | Enfoque en Ciberseguridad",
    font=("Montserrat", 14),
    fg=GRIS,
    bg=NEGRO_TARJETA
)
subtitulo.pack(pady=(0, 20))

# ==============================
# INFORMACIÓN (ACTUALIZADA)
# ==============================

datos = [
    "Edad: 20 años",
    "Ubicación: Colombia",
    "Intereses: Ciberseguridad y Desarrollo",
    "Mentalidad: Disciplina, enfoque y mejora continua"
]

for dato in datos:
    label = tk.Label(
        card,
        text=dato,
        font=("Montserrat", 13),
        fg=BLANCO,
        bg=NEGRO_TARJETA
    )
    label.pack(pady=6)

# ==============================
# RELOJ EN VIVO
# ==============================

reloj = tk.Label(card, font=("Montserrat", 11), fg=GRIS, bg=NEGRO_TARJETA)
reloj.pack(pady=15)

def actualizar_reloj():
    ahora = datetime.now().strftime("%d/%m/%Y  |  %H:%M:%S")
    reloj.config(text=ahora)
    ventana.after(1000, actualizar_reloj)

# ==============================
# BOTÓN PREMIUM CORREGIDO
# ==============================

def cerrar():
    ventana.destroy()

def hover_enter(e):
    boton.config(bg=FUCSIA_SUAVE)

def hover_leave(e):
    boton.config(bg=FUCSIA)

boton = tk.Button(
    card,
    text=" CERRAR ",
    font=("Montserrat", 12, "bold"),
    bg=FUCSIA,
    fg="white",
    activebackground=FUCSIA_SUAVE,
    bd=0,
    padx=40,
    pady=10,
    cursor="hand2",
    command=cerrar
)
boton.pack(pady=20)

boton.bind("<Enter>", hover_enter)
boton.bind("<Leave>", hover_leave)

# ==============================
# INICIO
# ==============================

actualizar_reloj()
animar_glow()
fade_in()
ventana.mainloop()