import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class EncuestaApp:
    def __init__(self, master):
        self.master = master
        master.title("Encuesta de Teoría de Colas")
        master.geometry("950x750")

        # Preguntas
        self.preguntas = [
            "1. ¿Cuáles son los cuatro elementos comunes en la estructura de un problema de Líneas de Espera (Colas)?",
            "2. En la Teoría de Colas, ¿qué representa típicamente el parámetro λ (Lambda)?",
            "3. ¿Qué representa la disciplina de cola FIFO (First-In-First-Out)?",
            "4. ¿Cuál de los siguientes elementos es característico del SERVICIO en un sistema de colas?",
            "5. En la notación de Kendall (A/B/s), ¿qué significa la letra M?",
            "6. Si un sistema de colas tiene una fuente de entrada finita, ¿cómo se clasifica?",
            "7. En la notación de Kendall (A/B/s), ¿qué representa la letra D?"
        ]

        # Opciones
        self.opciones = [
            ["a) La tasa de servicio, el factor de utilización, el tiempo en el sistema y el costo total.",
             "b) Una población de clientes, una línea de espera, la instalación del servicio y una regla de prioridad.",
             "c) Los procesos de llegada Poissonianos, los modelos M/M/1, la simulación y los modelos no exponenciales.",
             "d) La distribución Binomial, la Geométrica, la Gamma y la Log-Normal."],

            ["a) El número medio de servidores disponibles.",
             "b) El tiempo medio que un cliente espera en la cola.",
             "c) El número medio de clientes que acceden al sistema por unidad de tiempo.",
             "d) El número medio de clientes atendidos por unidad de tiempo."],

            ["a) Se selecciona al azar (SIRO).",
             "b) El último en entrar es el primero en ser atendido (LIFO).",
             "c) El primero en llegar es el primero en ser atendido.",
             "d) La capacidad del sistema es infinita."],

            ["a) El tiempo medio de servicio (1/μ).",
             "b) El tiempo medio entre llegadas (1/λ).",
             "c) La población de clientes impacientes.",
             "d) La distribución Binomial."],

            ["a) Que la distribución es Degenerada.",
             "b) Que el tiempo sigue una distribución Erlang.",
             "c) Que la distribución es Exponencial (llegadas Poisson).",
             "d) Que la distribución es General (arbitraria)."],

            ["a) Sistema abierto.",
             "b) Sistema cerrado (número constante de clientes).",
             "c) Modelo M/M/∞ (infinitos servidores).",
             "d) Significa que el servidor cuesta Cs por hora."],

            ["a) Distribución Erlang (Ek).",
             "b) Distribución de Poisson.",
             "c) Distribución Constante o Determinista.",
             "d) Distribución General (G)."]
        ]

        # Respuestas correctas
        self.respuestas_correctas = ["a", "c", "c", "a", "c", "b", "c"]

        # Diccionario para respuestas del usuario
        self.respuestas_usuario = {}

        # Crear interfaz
        self.crear_ui()

    def crear_ui(self):
        # Canvas con scroll
        contenedor = tk.Canvas(self.master)
        scrollbar = ttk.Scrollbar(self.master, orient="vertical", command=contenedor.yview)
        frame_principal = ttk.Frame(contenedor)

        frame_principal.bind(
            "<Configure>",
            lambda e: contenedor.configure(scrollregion=contenedor.bbox("all"))
        )

        contenedor.create_window((0, 0), window=frame_principal, anchor="nw")
        contenedor.configure(yscrollcommand=scrollbar.set)
        contenedor.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # 🔹 Título principal
        ttk.Label(
            frame_principal,
            text="MODELOS DE COLAS",
            font=("Arial", 18, "bold"),
            foreground="#003366",  # Azul oscuro
            anchor="center",
        ).pack(pady=15)

        # Añadir preguntas y opciones
        for i, pregunta in enumerate(self.preguntas):
            ttk.Label(
                frame_principal,
                text=pregunta,
                wraplength=850,
                font=("Arial", 11, "bold")
            ).pack(padx=10, pady=5, anchor="w")

            var = tk.StringVar()
            self.respuestas_usuario[pregunta] = var

            for opcion in self.opciones[i]:
                ttk.Radiobutton(
                    frame_principal,
                    text=opcion,
                    variable=var,
                    value=opcion[0].lower()
                ).pack(padx=30, anchor="w")

        # Botón para enviar respuestas
        ttk.Button(
            frame_principal,
            text="Enviar y Calificar",
            command=self.validar_respuestas
        ).pack(pady=20)

    def validar_respuestas(self):
        puntaje = 0
        total = len(self.preguntas)

        # Validar respuestas
        for i, pregunta in enumerate(self.preguntas):
            respuesta_usuario = self.respuestas_usuario[pregunta].get()
            if respuesta_usuario == self.respuestas_correctas[i]:
                puntaje += 1

        # Mostrar resultado
        messagebox.showinfo(
            "Resultado",
            f"Tu puntaje final es: {puntaje}/{total}\n"
            f"Porcentaje: {puntaje/total*100:.1f}%"
        )

        # Mostrar gráfico
        self.mostrar_grafico(puntaje, total)

    def mostrar_grafico(self, puntaje, total):
        incorrectas = total - puntaje
        fig, ax = plt.subplots(figsize=(4, 4))
        ax.pie([puntaje, incorrectas],
               labels=["Correctas", "Incorrectas"],
               autopct='%1.1f%%', startangle=90)
        ax.set_title("Resultados de la Encuesta")

        ventana_grafico = tk.Toplevel(self.master)
        ventana_grafico.title("Gráfico de Resultados")

        canvas = FigureCanvasTkAgg(fig, master=ventana_grafico)
        canvas.draw()
        canvas.get_tk_widget().pack()

# Ejecutar
if __name__ == "__main__":
    root = tk.Tk()
    app = EncuestaApp(root)
    root.mainloop()