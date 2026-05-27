from tkinter import *
from tkinter import ttk
from tkinter import messagebox

def saludar():
    nombre = entrada.get()
    messagebox.showinfo("Saludo", f"Hola, {nombre}!")

def limpiar(): 
    entrada.delete(0, END)

root = Tk()
root.title("Aplicación de Saludo")
root.geometry("400x200")
root.configure(bg="#000000")

frm = Frame(root, bg="#59ac29")
frm.grid()

lbl = Label(frm, text="Ingrese su nombre:", bg="#390a77", fg="#ffffff", font=("Arial", 14))
lbl.grid(column=0, row=0, columnspan=3, pady=10)

entrada = Entry(frm, font=("Arial", 14), width=25)
entrada.grid(column=0, row=1, columnspan=3, pady=10)

btn_saludar = Button(frm, text="Saludar", command=saludar, bg="#730a77", fg="#1a9685", font=("Arial", 12))
btn_saludar.grid(column=0, row=2, padx=5)

btn_limpiar = Button(frm, text="Limpiar", command=limpiar, bg="#730a77", fg="#991717", font=("Arial", 12))
btn_limpiar.grid(column=1, row=2, padx=5)

btn_salir = Button(frm, text="Salir", command=root.destroy, bg="#730a77", fg="#236b1a", font=("Arial", 12))
btn_salir.grid(column=2, row=2, padx=5)

root.mainloop()