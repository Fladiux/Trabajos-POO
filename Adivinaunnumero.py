
from tkinter import *
from tkinter import messagebox 
import random

# número secreto
número_secreto = random.randint(1, 100)

def verificar():
    global número_secreto

    intento = int(entrada.get())
    if intento < número_secreto:
        messagebox.showinfo("Resultado", "¡Demasiado bajo!")
    elif intento > número_secreto:
        messagebox.showinfo("Resultado", "¡Demasiado alto!")
    else:
        messagebox.showinfo("Resultado", "¡Correcto! ¡Has adivinado el número!")
        número_secreto = random.randint(1, 100)  # Generar un nuevo número secreto
        resultado.config(text="¡Nuevo número generado! Intenta adivinarlo.")

def limpiar():
    entrada.delete(0, END)
    resultado.config(text="")

# Configuración de la ventana
root = Tk()
root.title("Adivina el número")
root.geometry("300x200")
root.config(bg="#ADD0E9")

#Titulo
Label(
    root,
    text="¡Bienvenido al juego de adivinar el número!",
    font=("Arial", 14),
    bg="#ADD0E9",
    fg="navy"
).pack(pady=10)

#Instrucciones
Label(
    root,
    text="Ingresa un número del 1 al 100",
    font=("Arial", 12),
    bg="#ADD0E9").pack()

#Entrada
entrada = Entry(root, font=("Arial", 12))
entrada.pack(pady=10)   

#Botones
Button(
    root,
    text="Verificar",
    command=verificar,
    bg="green",
    fg="white",
    ).pack(pady=5)

Button(
    root,
    text="Limpiar",
    command=limpiar,
    bg="red",
    fg="white"
).pack(pady=5)

Button(
    root,
    text="Salir",
    command=root.destroy,
    bg="black",
    fg="white"
).pack(pady=5)

#Resultado
resultado = Label(root, text="", font=("Arial", 12), bg="#ADD0E9")

resultado.pack(pady=10)

root.mainloop()
