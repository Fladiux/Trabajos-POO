from tkinter import Tk, ttk

if __name__ == "__main__":
    root = Tk()
    root.title("Mi Aplicación")
    
    frm = ttk.Frame(root, padding=10)
    frm.grid()

    lbl = ttk.Label(frm, text="Ventana Python - ")
    lbl.grid(column=0, row=0)

    btn = ttk.Button(frm, text="Salir", command=root.destroy)
    btn.grid(column=1, row=0)

    btn = ttk.Button(frm, text="Información", command=root.destroy)
    btn.grid(column=2, row=0)
    root.mainloop()

    
    