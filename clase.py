import os
os.system("cls")
class Lista:
    def __init__(self):
        self.lista = input("Ingrese una lista de frutas separadas por comas: ").split(",")

    def guardar_en_archivo(self):
        """Guarda la lista en un archivo de texto"""
        with open("lista_frutas.txt", "w") as archivo:
            for elemento in self.lista:
                archivo.write(elemento + "\n")
        print("Lista guardada exitosamente en 'lista_frutas.txt'")

mi_lista = Lista()           
mi_lista.guardar_en_archivo() 
