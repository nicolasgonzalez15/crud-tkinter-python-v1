import tkinter as tk 
from vistas.vista import Frame
from include.menu import barrita_menu

def main():
    ventana = tk.Tk() # Instanciando ventana
    ventana.title("CRUD Películas v1.0")
    ventana.resizable(0,0)

    app = Frame(root=ventana) # Instanciar frame, recibe ventana como ventana raiz

    barrita_menu(ventana)

    ventana.mainloop() # Para que no se cierre ventana


if __name__ == '__main__':
    main()
