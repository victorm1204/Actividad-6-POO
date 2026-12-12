
import tkinter as tk
from tkinter import messagebox
import os

# Clase GestorContactos
class GestorContactos:
    def __init__(self):
        self.nombre_archivo="friendsContact.txt"

    def crear_contacto(self,nombre,numero):
        contactos=self.leer_contactos()

        for contacto in contactos:
            if contacto[0]==nombre or contacto[1]==numero:
                raise ValueError("El nombre o número ya existe.")

        with open(self.nombre_archivo,"a",encoding="utf-8") as archivo:
            archivo.write(f"{nombre}!{numero}\n")

    def leer_contactos(self):
        if not os.path.exists(self.nombre_archivo):
            open(self.nombre_archivo,"w",encoding="utf-8").close()

        contactos=[]
        with open(self.nombre_archivo,"r",encoding="utf-8") as archivo:
            for linea in archivo:
                linea=linea.strip()
                if linea and "!" in linea:
                    nombre,numero=linea.split("!",1)
                    contactos.append([nombre,numero])
        return contactos

    def actualizar_contacto(self,nombre,nuevo_numero):
        contactos=self.leer_contactos()
        encontrado=False

        with open("temp.txt","w",encoding="utf-8") as temporal:
            for contacto in contactos:
                if contacto[0]==nombre:
                    temporal.write(f"{nombre}!{nuevo_numero}\n")
                    encontrado=True
                else:
                    temporal.write(f"{contacto[0]}!{contacto[1]}\n")

        if encontrado:
            os.replace("temp.txt",self.nombre_archivo)
        else:
            os.remove("temp.txt")
            raise ValueError("El contacto no existe.")

    def eliminar_contacto(self,nombre):
        contactos=self.leer_contactos()
        encontrado=False

        with open("temp.txt","w",encoding="utf-8") as temporal:
            for contacto in contactos:
                if contacto[0]==nombre:
                    encontrado=True
                else:
                    temporal.write(f"{contacto[0]}!{contacto[1]}\n")

        if encontrado:
            os.replace("temp.txt",self.nombre_archivo)
        else:
            os.remove("temp.txt")
            raise ValueError("El contacto no existe.")

# Clase VentanaPrincipal
class VentanaPrincipal:
    def __init__(self,ventana):
        self.ventana=ventana
        self.gestor=GestorContactos()
        self.ventana.title("Gestion de contactos")
        self.ventana.geometry("500x450")
        self.ventana.configure(bg="#ADD8E6")
        self.crear_interfaz()

    def crear_interfaz(self):
        tk.Label(self.ventana,text="Gestion de contactos",font=("Arial",16),bg="#ADD8E6").pack(pady=15)

        marco=tk.Frame(self.ventana,bg="#ADD8E6")
        marco.pack(pady=10)

        tk.Label(marco,text="Nombre:",font=("Arial",11),bg="#ADD8E6").grid(row=0,column=0,padx=10,pady=8,sticky="w")
        self.nombre=tk.Entry(marco,font=("Arial",11),width=25)
        self.nombre.grid(row=0,column=1,pady=8)

        tk.Label(marco,text="Numero:",font=("Arial",11),bg="#ADD8E6").grid(row=1,column=0,padx=10,pady=8,sticky="w")
        self.numero=tk.Entry(marco,font=("Arial",11),width=25)
        self.numero.grid(row=1,column=1,pady=8)

        botones=tk.Frame(self.ventana,bg="#ADD8E6")
        botones.pack(pady=10)

        tk.Button(botones,text="Create",font=("Arial",10),bg="green",fg="white",width=10,command=self.crear).grid(row=0,column=0,padx=5,pady=5)
        tk.Button(botones,text="Read",font=("Arial",10),bg="green",fg="white",width=10,command=self.leer).grid(row=0,column=1,padx=5,pady=5)
        tk.Button(botones,text="Update",font=("Arial",10),bg="green",fg="white",width=10,command=self.actualizar).grid(row=0,column=2,padx=5,pady=5)
        tk.Button(botones,text="Delete",font=("Arial",10),bg="green",fg="white",width=10,command=self.eliminar).grid(row=0,column=3,padx=5,pady=5)

        self.salida=tk.Text(self.ventana,width=55,height=12,font=("Arial",10))
        self.salida.pack(padx=15,pady=10)

    def validar_datos(self):
        nombre=self.nombre.get().strip()
        numero=self.numero.get().strip()

        if not nombre or not numero:
            raise ValueError("Complete los dos campos.")

        if "!" in nombre or "\n" in nombre:
            raise ValueError("El nombre contiene caracteres no permitidos.")

        if not numero.isdigit():
            raise ValueError("El numero debe contener solamente digitos.")

        return nombre,numero

    def crear(self):
        try:
            nombre,numero=self.validar_datos()
            self.gestor.crear_contacto(nombre,numero)
            messagebox.showinfo("Mensaje","Contacto agregado correctamente.")
            self.limpiar_campos()
        except (ValueError,OSError) as error:
            messagebox.showerror("Error",str(error))

    def leer(self):
        try:
            contactos=self.gestor.leer_contactos()
            self.salida.delete("1.0",tk.END)

            if not contactos:
                self.salida.insert(tk.END,"No hay contactos registrados.")
                return

            for nombre,numero in contactos:
                self.salida.insert(tk.END,f"Nombre: {nombre}\nNumero: {numero}\n\n")
        except OSError as error:
            messagebox.showerror("Error",str(error))

    def actualizar(self):
        try:
            nombre,numero=self.validar_datos()
            self.gestor.actualizar_contacto(nombre,numero)
            messagebox.showinfo("Mensaje","Contacto actualizado correctamente.")
            self.limpiar_campos()
        except (ValueError,OSError) as error:
            messagebox.showerror("Error",str(error))

    def eliminar(self):
        nombre=self.nombre.get().strip()

        if not nombre:
            messagebox.showerror("Error","Ingrese el nombre del contacto.")
            return

        try:
            self.gestor.eliminar_contacto(nombre)
            messagebox.showinfo("Mensaje","Contacto eliminado correctamente.")
            self.limpiar_campos()
        except (ValueError,OSError) as error:
            messagebox.showerror("Error",str(error))

    def limpiar_campos(self):
        self.nombre.delete(0,tk.END)
        self.numero.delete(0,tk.END)

def principal():
    ventana=tk.Tk()
    VentanaPrincipal(ventana)
    ventana.mainloop()

principal()
