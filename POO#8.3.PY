import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import math
import os


# =========================================================
# CLASE PADRE
# =========================================================
class FiguraGeometrica:
    def __init__(self):
        self.volumen = 0
        self.superficie = 0

    def get_volumen(self):
        return self.volumen

    def get_superficie(self):
        return self.superficie


# =========================================================
# CILINDRO
# =========================================================
class Cilindro(FiguraGeometrica):
    def __init__(self, radio, altura):
        super().__init__()
        self.radio = radio
        self.altura = altura
        self.volumen = self.calcular_volumen()
        self.superficie = self.calcular_superficie()

    def calcular_volumen(self):
        return math.pi * self.altura * (self.radio ** 2)

    def calcular_superficie(self):
        return (2 * math.pi * self.radio * self.altura) + \
               (2 * math.pi * (self.radio ** 2))


# =========================================================
# ESFERA
# =========================================================
class Esfera(FiguraGeometrica):
    def __init__(self, radio):
        super().__init__()
        self.radio = radio
        self.volumen = self.calcular_volumen()
        self.superficie = self.calcular_superficie()

    def calcular_volumen(self):
        return (4 / 3) * math.pi * (self.radio ** 3)

    def calcular_superficie(self):
        return 4 * math.pi * (self.radio ** 2)


# =========================================================
# PIRÁMIDE
# =========================================================
class Piramide(FiguraGeometrica):
    def __init__(self, base, altura, apotema):
        super().__init__()
        self.base = base
        self.altura = altura
        self.apotema = apotema
        self.volumen = self.calcular_volumen()
        self.superficie = self.calcular_superficie()

    def calcular_volumen(self):
        return ((self.base ** 2) * self.altura) / 3

    def calcular_superficie(self):
        area_base = self.base ** 2
        area_lateral = 2 * self.base * self.apotema
        return area_base + area_lateral


# =========================================================
# CUBO
# =========================================================
class Cubo(FiguraGeometrica):
    def __init__(self, lado):
        super().__init__()
        self.lado = lado
        self.volumen = self.calcular_volumen()
        self.superficie = self.calcular_superficie()

    def calcular_volumen(self):
        return self.lado ** 3

    def calcular_superficie(self):
        return 6 * (self.lado ** 2)


# =========================================================
# PRISMA RECTANGULAR
# =========================================================
class Prisma(FiguraGeometrica):
    def __init__(self, largo, ancho, altura):
        super().__init__()
        self.largo = largo
        self.ancho = ancho
        self.altura = altura
        self.volumen = self.calcular_volumen()
        self.superficie = self.calcular_superficie()

    def calcular_volumen(self):
        return self.largo * self.ancho * self.altura

    def calcular_superficie(self):
        return 2 * (
            (self.largo * self.ancho) +
            (self.largo * self.altura) +
            (self.ancho * self.altura)
        )


# =========================================================
# FUNCIÓN PARA CARGAR IMÁGENES
# =========================================================
def cargar_imagen(ruta, ancho=120, alto=120):
    try:
        imagen = Image.open(ruta)
        imagen = imagen.resize((ancho, alto))
        return ImageTk.PhotoImage(imagen)
    except:
        return None


# =========================================================
# VENTANA BASE
# =========================================================
class VentanaBase:
    def mostrar_imagen(self, ruta):
        imagen = cargar_imagen(ruta)

        if imagen:
            self.imagen = imagen
            label_imagen = tk.Label(self.ventana, image=imagen)
            label_imagen.place(x=320, y=20)


# =========================================================
# VENTANA CILINDRO
# =========================================================
class VentanaCilindro(VentanaBase):
    def __init__(self):
        self.ventana = tk.Toplevel()
        self.ventana.title("Cilindro")
        self.ventana.geometry("500x300")

        tk.Label(self.ventana, text="Radio:").place(x=20, y=20)
        self.radio = tk.Entry(self.ventana)
        self.radio.place(x=120, y=20)

        tk.Label(self.ventana, text="Altura:").place(x=20, y=60)
        self.altura = tk.Entry(self.ventana)
        self.altura.place(x=120, y=60)

        tk.Button(
            self.ventana,
            text="Calcular",
            command=self.calcular
        ).place(x=120, y=100)

        self.resultado = tk.Label(self.ventana, text="")
        self.resultado.place(x=20, y=160)

        self.mostrar_imagen("cilindro.png")

    def calcular(self):
        try:
            r = float(self.radio.get())
            h = float(self.altura.get())

            c = Cilindro(r, h)

            self.resultado.config(
                text=f"Volumen: {c.get_volumen():.2f}\n"
                    f"Superficie: {c.get_superficie():.2f}"
            )

        except:
            messagebox.showerror("Error", "Datos inválidos")


# =========================================================
# VENTANA ESFERA
# =========================================================
class VentanaEsfera(VentanaBase):
    def __init__(self):
        self.ventana = tk.Toplevel()
        self.ventana.title("Esfera")
        self.ventana.geometry("500x300")

        tk.Label(self.ventana, text="Radio:").place(x=20, y=20)
        self.radio = tk.Entry(self.ventana)
        self.radio.place(x=120, y=20)

        tk.Button(
            self.ventana,
            text="Calcular",
            command=self.calcular
        ).place(x=120, y=60)

        self.resultado = tk.Label(self.ventana, text="")
        self.resultado.place(x=20, y=120)

        self.mostrar_imagen("esfera.png")

    def calcular(self):
        try:
            r = float(self.radio.get())

            e = Esfera(r)

            self.resultado.config(
                text=f"Volumen: {e.get_volumen():.2f}\n"
                    f"Superficie: {e.get_superficie():.2f}"
            )

        except:
            messagebox.showerror("Error", "Datos inválidos")


# =========================================================
# VENTANA PIRÁMIDE
# =========================================================
class VentanaPiramide(VentanaBase):
    def __init__(self):
        self.ventana = tk.Toplevel()
        self.ventana.title("Pirámide")
        self.ventana.geometry("500x350")

        tk.Label(self.ventana, text="Base:").place(x=20, y=20)
        self.base = tk.Entry(self.ventana)
        self.base.place(x=120, y=20)

        tk.Label(self.ventana, text="Altura:").place(x=20, y=60)
        self.altura = tk.Entry(self.ventana)
        self.altura.place(x=120, y=60)

        tk.Label(self.ventana, text="Apotema:").place(x=20, y=100)
        self.apotema = tk.Entry(self.ventana)
        self.apotema.place(x=120, y=100)

        tk.Button(
            self.ventana,
            text="Calcular",
            command=self.calcular
        ).place(x=120, y=140)

        self.resultado = tk.Label(self.ventana, text="")
        self.resultado.place(x=20, y=200)

        self.mostrar_imagen("piramide.png")

    def calcular(self):
        try:
            b = float(self.base.get())
            h = float(self.altura.get())
            a = float(self.apotema.get())

            p = Piramide(b, h, a)

            self.resultado.config(
                text=f"Volumen: {p.get_volumen():.2f}\n"
                    f"Superficie: {p.get_superficie():.2f}"
            )

        except:
            messagebox.showerror("Error", "Datos inválidos")


# =========================================================
# VENTANA CUBO
# =========================================================
class VentanaCubo(VentanaBase):
    def __init__(self):
        self.ventana = tk.Toplevel()
        self.ventana.title("Cubo")
        self.ventana.geometry("500x300")

        tk.Label(self.ventana, text="Lado:").place(x=20, y=20)
        self.lado = tk.Entry(self.ventana)
        self.lado.place(x=120, y=20)

        tk.Button(
            self.ventana,
            text="Calcular",
            command=self.calcular
        ).place(x=120, y=60)

        self.resultado = tk.Label(self.ventana, text="")
        self.resultado.place(x=20, y=120)

        self.mostrar_imagen("cubo.png")

    def calcular(self):
        try:
            l = float(self.lado.get())

            c = Cubo(l)

            self.resultado.config(
                text=f"Volumen: {c.get_volumen():.2f}\n"
                    f"Superficie: {c.get_superficie():.2f}"
            )

        except:
            messagebox.showerror("Error", "Datos inválidos")


# =========================================================
# VENTANA PRISMA
# =========================================================
class VentanaPrisma(VentanaBase):
    def __init__(self):
        self.ventana = tk.Toplevel()
        self.ventana.title("Prisma")
        self.ventana.geometry("500x350")

        tk.Label(self.ventana, text="Largo:").place(x=20, y=20)
        self.largo = tk.Entry(self.ventana)
        self.largo.place(x=120, y=20)

        tk.Label(self.ventana, text="Ancho:").place(x=20, y=60)
        self.ancho = tk.Entry(self.ventana)
        self.ancho.place(x=120, y=60)

        tk.Label(self.ventana, text="Altura:").place(x=20, y=100)
        self.altura = tk.Entry(self.ventana)
        self.altura.place(x=120, y=100)

        tk.Button(
            self.ventana,
            text="Calcular",
            command=self.calcular
        ).place(x=120, y=140)

        self.resultado = tk.Label(self.ventana, text="")
        self.resultado.place(x=20, y=200)

        self.mostrar_imagen("prisma.png")

    def calcular(self):
        try:
            l = float(self.largo.get())
            a = float(self.ancho.get())
            h = float(self.altura.get())

            p = Prisma(l, a, h)

            self.resultado.config(
                text=f"Volumen: {p.get_volumen():.2f}\n"
                    f"Superficie: {p.get_superficie():.2f}"
            )

        except:
            messagebox.showerror("Error", "Datos inválidos")


# =========================================================
# VENTANA PRINCIPAL
# =========================================================
class VentanaPrincipal:
    def __init__(self, root):
        self.root = root
        self.root.title("Figuras Geométricas")
        self.root.geometry("600x300")
        self.root.resizable(False, False)

        titulo = tk.Label(
            root,
            text="FIGURAS GEOMÉTRICAS",
            font=("Arial", 18, "bold")
        )
        titulo.pack(pady=20)

        botones = [
            ("Cilindro", VentanaCilindro),
            ("Esfera", VentanaEsfera),
            ("Pirámide", VentanaPiramide),
            ("Cubo", VentanaCubo),
            ("Prisma", VentanaPrisma)
        ]

        y = 80

        for texto, ventana in botones:
            tk.Button(
                root,
                text=texto,
                width=20,
                command=ventana
            ).place(x=200, y=y)

            y += 40


# =========================================================
# MAIN
# =========================================================
if __name__ == "__main__":
    root = tk.Tk()
    app = VentanaPrincipal(root)
    root.mainloop()