def mostrar_menu():
    print("============= MENÚ PRINCIPAL =============")
    print("1.- Stock por plataforma.")
    print("2.- Busqueda de juegos por rango de precio.")
    print("3.- Actualizar precio de juego.")
    print("4.- Agregar juego.")
    print("5.- Eliminar juego.")
    print("6.- Salir.")
    print("==========================================")

def leer_menu():
    
    
    mostrar_menu()
    
    
    while True:
        
        try:
            opcion = int(input("Seleccion una opcion (1/6): "))
            if opcion < 1 and opcion > 6:
                return opcion
            else:
                print("ERROR")
                break
        except Exception:
            print("ERROR.")
            return mostrar_menu()

def stock_plataforma(plataforma):
    if (len/{plataforma}) == 0:
        print("Sin existencias")
        return

def stock(stock):

    if stock < 0:
        return False
    return True

def precio_juego(precio):

    if precio < 0:
        return False
    return True

def codigo(codigo):
    if codigo.strip() == "":
        return False
    return True

def titulo(titulo):
    if titulo.strip() == "":
        return False
    return True

def clasificacion(clasificacion):
    if clasificacion == "M" or "E" or "T":
        return True
    return False

def editor(editor):
    if editor.strip() == "":
        return False
    return True

def genero(genero):
    if genero.strip() == "":
        return False
    return True

def multiplayer(multiplayer):
    
    multiplayer = input("¿Multiplayer? (s/n): ")
    if multiplayer == "s" or multiplayer == "n":
        return True
    return False



def agregar_juego(juego):
        
        codigo = int(input("Ingresa codigo: "))
        if codigo(codigo) == False:
            print("El campo no puede estar en blanco")
            return
        else: 
            print(f"Codigo {codigo}")
        titulo = input("Ingresar titulo: ")
        if titulo(titulo) == False:
            print("El campo no puede estar en blanco")
            return
        
        plataforma = input("Ingrese plataforma: ")
        if plataforma(plataforma) == False:
            print("El campo no puede estar en blanco")
            return
        genero = input("Ingrese genero: ")
        if genero(genero) == False:
            print("El campo no puede estar en blanco")
            return
        clasificacion = input("Ingrese clasificacion(E - T - M): ")
        if clasificacion(clasificacion) == False:
            print("El campo no puede estar en blanco")
            return
        multiplayer = input("¿Es multiplayer?(S/N): ")
        if multiplayer(multiplayer) == False:
            print("presiona S o N")
            return 
        
        editor = input("Ingrese editor:")
        if editor(editor) == False:
            print("El campo no puede estar en blanco")
            return
        precio = int(input("Ingrese precio:"))
        if precio_juego(precio) == False:
            print("ERROR, INTENTA DE NUEVO")
            return
        stock = int(input("Ingrese stock: "))
        if stock(stock) == False:
            print("ERROR, INTENTA DE NUEVO")
            return
        ficha = {
            "codigo": codigo,
            "titulo": titulo,
            "plataforma": plataforma,
            "genero": genero,
            "clasificacion": clasificacion,
            "multiplayer": multiplayer,
            "editor": editor,
            "precio": precio,
            "stock": stock}    
        juego.append(ficha)

        inventario = {
            "codigo": codigo[precio][stock], 
            "codigo": codigo[precio][stock], 
            "codigo": codigo[precio][stock], 
            "codigo": codigo[precio][stock], 
            "codigo": codigo[precio][stock], 


                      }
def buscar_juego(juego):
    for i in range (len/{juego}):
        if juego [i]["titulo"] == buscar_juego:
            return i
    return -i
def eliminar_juego(juego):
    eliminar = input("Ingresa juego a eliminar: ")
    posicion = buscar_juego(juego, eliminar)

    if posicion == -1:
        print("ERROR")
        return
    else:
        del posicion[eliminar]

def actualizar_precio(codigo):
    if (len/{codigo}) == 0:
        "codigo" == False
    else:
        "codigo"== True
        


juego = []   
while True: 
    opcion = leer_menu()
    
    
    
    if opcion == "1":
        pass
    elif opcion == "2":
        buscar = input("Busca tu juego:")
        if buscar == buscar_juego(juego):
            print(f"Juego encontrado: {buscar}")
        else:
            print("Juego inexistente...")
    elif opcion == "3":
        actualizar_precio(codigo)
    elif opcion == "4":
        agregar_juego(juego)
    elif opcion == "5":
        eliminar_juego(juego)
    elif opcion == "6":
        print("programa finalizado.")
        break 