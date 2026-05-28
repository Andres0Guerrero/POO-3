import tkinter as tk
from tkinter import messagebox
import math


# Clase Notas
class Notas:

    def __init__(self):
        self.listaNotas = [0] * 5

    # Método para calcular promedio
    def calcularPromedio(self):
        suma = 0

        for i in range(len(self.listaNotas)):
            suma = suma + self.listaNotas[i]

        return suma / len(self.listaNotas)

    # Método para calcular desviación estándar
    def calcularDesviacion(self):

        prom = self.calcularPromedio()
        suma = 0

        for i in range(len(self.listaNotas)):
            suma += math.pow(self.listaNotas[i] - prom, 2)

        return math.sqrt(suma / len(self.listaNotas))

    # Método para calcular la nota menor
    def calcularMenor(self):

        menor = self.listaNotas[0]

        for i in range(len(self.listaNotas)):

            if self.listaNotas[i] < menor:
                menor = self.listaNotas[i]

        return menor

    # Método para calcular la nota mayor
    def calcularMayor(self):

        mayor = self.listaNotas[0]

        for i in range(len(self.listaNotas)):

            if self.listaNotas[i] > mayor:
                mayor = self.listaNotas[i]

        return mayor


# Clase VentanaPrincipal
class VentanaPrincipal:

    def __init__(self):

        # Ventana principal
        self.ventana = tk.Tk()
        self.ventana.title("Notas")
        self.ventana.geometry("280x380")
        self.ventana.resizable(False, False)

        self.inicio()

        self.ventana.mainloop()

    # Método que crea la ventana
    def inicio(self):

        # Nota 1
        self.nota1 = tk.Label(self.ventana, text="Nota 1:")
        self.nota1.place(x=20, y=20)

        self.campoNota1 = tk.Entry(self.ventana)
        self.campoNota1.place(x=105, y=20, width=135)

        # Nota 2
        self.nota2 = tk.Label(self.ventana, text="Nota 2:")
        self.nota2.place(x=20, y=50)

        self.campoNota2 = tk.Entry(self.ventana)
        self.campoNota2.place(x=105, y=50, width=135)

        # Nota 3
        self.nota3 = tk.Label(self.ventana, text="Nota 3:")
        self.nota3.place(x=20, y=80)

        self.campoNota3 = tk.Entry(self.ventana)
        self.campoNota3.place(x=105, y=80, width=135)

        # Nota 4
        self.nota4 = tk.Label(self.ventana, text="Nota 4:")
        self.nota4.place(x=20, y=110)

        self.campoNota4 = tk.Entry(self.ventana)
        self.campoNota4.place(x=105, y=110, width=135)

        # Nota 5
        self.nota5 = tk.Label(self.ventana, text="Nota 5:")
        self.nota5.place(x=20, y=140)

        self.campoNota5 = tk.Entry(self.ventana)
        self.campoNota5.place(x=105, y=140, width=135)

        # Botón calcular
        self.calcular = tk.Button(
            self.ventana,
            text="Calcular",
            command=self.actionPerformedCalcular
        )

        self.calcular.place(x=20, y=170, width=100)

        # Botón limpiar
        self.limpiar = tk.Button(
            self.ventana,
            text="Limpiar",
            command=self.actionPerformedLimpiar
        )

        self.limpiar.place(x=125, y=170, width=80)

        # Resultados
        self.promedio = tk.Label(self.ventana, text="Promedio = ")
        self.promedio.place(x=20, y=210)

        self.desviacion = tk.Label(self.ventana, text="Desviación = ")
        self.desviacion.place(x=20, y=240)

        self.mayor = tk.Label(self.ventana, text="Nota mayor = ")
        self.mayor.place(x=20, y=270)

        self.menor = tk.Label(self.ventana, text="Nota menor = ")
        self.menor.place(x=20, y=300)

    # Evento botón calcular
    def actionPerformedCalcular(self):

        try:

            # Verificar campos vacíos
            if (
                self.campoNota1.get() == "" or
                self.campoNota2.get() == "" or
                self.campoNota3.get() == "" or
                self.campoNota4.get() == "" or
                self.campoNota5.get() == ""
            ):

                messagebox.showwarning(
                    "Advertencia",
                    "Debe ingresar las cinco notas"
                )

                return

            notas = Notas()

            notas.listaNotas[0] = float(self.campoNota1.get())
            notas.listaNotas[1] = float(self.campoNota2.get())
            notas.listaNotas[2] = float(self.campoNota3.get())
            notas.listaNotas[3] = float(self.campoNota4.get())
            notas.listaNotas[4] = float(self.campoNota5.get())

            # Mostrar resultados
            self.promedio.config(
                text="Promedio = {:.2f}".format(
                    notas.calcularPromedio()
                )
            )

            self.desviacion.config(
                text="Desviación estándar = {:.2f}".format(
                    notas.calcularDesviacion()
                )
            )

            self.mayor.config(
                text="Valor mayor = {}".format(
                    notas.calcularMayor()
                )
            )

            self.menor.config(
                text="Valor menor = {}".format(
                    notas.calcularMenor()
                )
            )

        except ValueError:

            messagebox.showerror(
                "Error",
                "Ingrese únicamente valores numéricos"
            )

    # Evento botón limpiar
    def actionPerformedLimpiar(self):

        self.campoNota1.delete(0, tk.END)
        self.campoNota2.delete(0, tk.END)
        self.campoNota3.delete(0, tk.END)
        self.campoNota4.delete(0, tk.END)
        self.campoNota5.delete(0, tk.END)


# Clase Principal
class Principal:

    @staticmethod
    def main():
        VentanaPrincipal()


# Punto de entrada
if __name__ == "__main__":
    Principal.main()