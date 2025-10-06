from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, declarative_base
from models import Base, Product
from datetime import date
import time
from colorama import Fore, Style, init, Back

# Inicializar para colorama
init()

###############################################################################
# CONFIGURACIONES
###############################################################################

# imprimir errores
def printRed(texto):
    print(Fore.RED + str(texto) + Style.RESET_ALL)
#imprimir menu
def printGreen(texto):
    print(Fore.GREEN + str(texto) + Style.RESET_ALL)

#imprimir cli usuario e informaciones
def printYellow(texto):
    print(Fore.YELLOW + str(texto) + Style.RESET_ALL)

#imprimir resultados de consultas
def printCyan(texto):
    print(Fore.CYAN + str(texto) + Style.RESET_ALL)
#
# Configuración de la conexión a MySQL
engine = create_engine('mysql+pymysql://python:pyth0n@rabano.sytes.net/UAPA') 

# Crear las tablas en la base de datos
Base.metadata.create_all(engine) 

# Crear una sesión para interactuar con la base de datos
Session = sessionmaker(bind=engine)
session = Session()


#################################################################################
# FUNCIONES DE OCIONES DE MENU                                                  #
#################################################################################

def Lectura_TXT():

    
        with open("archivo.txt", "r", encoding="utf-8") as archivo:
            for l in archivo:
                print(l.strip())


        print()
        input(Fore.YELLOW + "Enter para volver al menú..." + Style.RESET_ALL)


def Insertar_Producto():
    #while True:

        nombre = input(Fore.YELLOW + "Nombre del Producto (0 para volver al menu anterior): " + Style.RESET_ALL)
        #if nombre == "0":
            #return
        #    break
        #printCyan(f"Procesando: {name}")

        descripcion = input(Fore.YELLOW + "Descripcion del Producto: " + Style.RESET_ALL)


# Crear un nuevo producto
##new_producto = Product(name='producto 1', description='este es el producto 1')
##session.add(new_producto)
##session.commit()

# a) tarea crear el codigo para crear otro producto, colocar el codigo debajo de este comentario

        nuevo_producto = Product(name=nombre , description = descripcion)
        session.add(nuevo_producto)
        session.commit()

        printCyan(f"ID insertado: {nuevo_producto.id}" )

 
        print()
        #input("Enter para volver al menú...")
        input(Fore.YELLOW + "Enter para volver al menú..." + Style.RESET_ALL)


def Actualizar_Producto():

# Actualizar un producto
##product.name = 'producto Actualizado'
##session.commit()

# c) tarea crear el codigo para actualizar otro producto, colocar el codigo debajo de este comentario    

    _id = input(Fore.YELLOW + "Introduce el ID que deseas actualizar:  " + Style.RESET_ALL)
    producto = session.query(Product).filter_by(id=_id).first()
   
    if producto:
        printCyan(f"ID: {producto.id} | name: {producto.name} | Description: {producto.description}")
        nombre = input(Fore.YELLOW + "Nombre del Producto: " + Style.RESET_ALL)
        descripcion = input(Fore.YELLOW + "Descripcion del Producto: " + Style.RESET_ALL)

        if nombre:
            producto.name= nombre

        if descripcion:
            producto.description = descripcion
            session.commit()
            printCyan(f"El producto con ID {producto.id} se actualizó correctamente")
    else:
        printRed("No se encontró el producto")

    print()
    input(Fore.YELLOW + "Enter para volver al menú..." + Style.RESET_ALL)


def Lista_Productos():

# Consultar todos los productos
    productos = session.query(Product).all()
    for product in productos:
        printCyan(product)

    print()
    input(Fore.YELLOW + "Enter para volver al menú..." + Style.RESET_ALL)


def Buscar_por_ID():

# Consultar un producto específico
##product = session.query(Product).filter_by(name='producto 1').first()
##print(product)

# b) tarea crear el codigo para consultar otro producto, colocar el codigo debajo de este comentario

    _id = input(Fore.YELLOW + "Introduce el ID que deseas buscar:  " + Style.RESET_ALL)
    producto = session.query(Product).filter_by(id=_id).first()
   
    if producto:
        printCyan(f"ID: {producto.id} | name: {producto.name} | Description: {producto.description}")

    else:
        printRed("No se encontró el producto")

    print()
    input(Fore.YELLOW + "Enter para volver al menú..." + Style.RESET_ALL)


def Buscar_por_Nombre():
    while True:

        _name = input(Fore.YELLOW + "Introduce el Nombre que deseas buscar (0 para volver al menu anterior):  " + Style.RESET_ALL)
        if _name == "0":
            #return
            break

        productos = session.query(Product).filter(Product.name.like(f"%{_name}%")).all()
    
        if productos:
            for producto in productos:
                printCyan(f"ID: {producto.id} | name: {producto.name} | Description: {producto.description}")

        else:
            printRed("No se encontró el producto")

        print()
        input(Fore.YELLOW + "Enter para volver al menú..." + Style.RESET_ALL)


def Eliminar_Producto():

# Eliminar un producto
#session.delete(product)
# d) tarea crear el codigo para eliminar el segundo producto agregado, colocar el codigo debajo de este comentario
##session.commit()

        try:
            _id = int(input(Fore.YELLOW + "Introduce el ID que deseas eliminar: " + Style.RESET_ALL))

        except ValueError:
                printRed("Debe ingresar un número válido")
                input(Fore.YELLOW + "Enter para volver al menú..." + Style.RESET_ALL)
                return
        
        producto = session.query(Product).filter_by(id=_id).first()
    
        if producto:
            printCyan(f"ID: {producto.id} | name: {producto.name} | Description: {producto.description}")

            confirmar = input(Fore.YELLOW + f"¿Seguro que deseas eliminar '{producto.name}'? (s/n): " + Style.RESET_ALL).lower()
            if confirmar != 's':
                printCyan("Eliminación cancelada.")
                input(Fore.YELLOW + "Enter para volver al menú..." + Style.RESET_ALL)
                return
            
            try:
                session.delete(producto)
                session.commit()
                printCyan(f"El producto con ID {producto.id} ('{producto.name}') se ha eliminado correctamente.")
            except Exception as e:
                session.rollback()
                printRed(f"Error al eliminar el producto: {e}")

        else:
            printRed("No se encontró el producto")

        print()
        input(Fore.YELLOW + "Enter para volver al menú..." + Style.RESET_ALL)


def salir():
    session.close()
    printYellow("¡Hasta luego!") 
    exit()

menu_opciones = {
    "1": Lectura_TXT,
    "2": Insertar_Producto,
    "3": Actualizar_Producto,
    "4": Lista_Productos,
    "5": Buscar_por_ID,
    "6": Buscar_por_Nombre,
    "7": Eliminar_Producto,
    "0": salir
}

def menu():


        while True:
            print(Fore.GREEN + r"""
                ███╗   ███╗███████╗███╗   ██╗██╗   ██╗
                ████╗ ████║██╔════╝████╗  ██║██║   ██║
                ██╔████╔██║█████╗  ██╔██╗ ██║██║   ██║
                ██║╚██╔╝██║██╔══╝  ██║╚██╗██║██║   ██║
                ██║ ╚═╝ ██║███████╗██║ ╚████║╚██████╔╝
                ╚═╝     ╚═╝╚══════╝╚═╝  ╚═══╝ ╚═════╝
                        === MENÚ PRINCIPAL ===
            """ + Style.RESET_ALL)


            printGreen("\n================= ELIGE LA OPCION DESEADA ===================")

            for clave, funcion in menu_opciones.items():
                if clave == "0":
                    printGreen("0. Salir" )
                else:
                    printGreen(f"{clave}. {funcion.__name__}")

            opcion = input(Fore.YELLOW + "Elige una opción: " + Style.RESET_ALL)
            accion = menu_opciones.get(opcion)
            if accion:
                accion()
            else:
                printRed("Opción inválida.")
                time.sleep(2)

menu()

