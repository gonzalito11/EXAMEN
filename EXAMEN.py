

# Diccionario de inventario: 'CODIGO': [precio, stock]
inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2]
}

# Diccionario de juegos basado exactamente en tu enunciado:
# 'CODIGO': [titulo, plataforma, genero, clasificacion, multiplayer(Bool), editor]
juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate']
}


# 2. FUNCIONES DE LAS OPCIONES


# Opción 1: Stock por plataforma
def stock_plataforma(plataforma):
    total_stock = 0
    plat_busqueda = plataforma.strip().upper()
    
    for cod, datos in juegos.items():
        if datos[1].upper() == plat_busqueda:
            if cod in inventario:
                total_stock += inventario[cod][1]
                
    print(f"El total de stock disponibles es: {total_stock}")


# --- Opción 2: Búsqueda por rango de precio ---
def busqueda_precio(p_min, p_max):
    resultados = []
    for cod, datos_inv in inventario.items():
        precio = datos_inv[0]
        stock = datos_inv[1]
        
        # Filtra por rango de precio y que tenga stock disponible (> 0)
        if p_min <= precio <= p_max and stock > 0:
            if cod in juegos:
                titulo = juegos[cod][0] # datos[0] es el Título
                resultados.append(f"{titulo}--{cod}")
                
    if len(resultados) == 0:
        print("No hay juegos en ese rango de precios.")
    else:
        resultados.sort()  # Ordena alfabéticamente por el Título
        print(f"Los juegos encontrados son: {resultados}")


# --- Opción 3: Actualizar precio de juego ---
def actualizar_precio(codigo, nuevo_precio):
    cod_upper = codigo.strip().upper()
    if cod_upper not in inventario:
        return False
    
    inventario[cod_upper][0] = nuevo_precio  # Modifica el precio
    return True


# --- Opción 4: Funciones de Validación Independientes ---
def validar_codigo(codigo):
    if not codigo or codigo.strip() == "" or codigo.strip().upper() in juegos:
        return False
    return True

def validar_titulo(titulo):
    return bool(titulo and titulo.strip())

def validar_plataforma(plataforma):
    return bool(plataforma and plataforma.strip())

def validar_genero(genero):
    return bool(genero and genero.strip())

def validar_clasificacion(clasificacion):
    return clasificacion.strip().upper() in ['E', 'T', 'M']

def validar_multiplayer(multiplayer):
    return multiplayer.strip().lower() in ['s', 'n']

def validar_editor(editor):
    return bool(editor and editor.strip())

def validar_precio(precio):
    return precio > 0

def validar_stock(stock):
    return stock >= 0


# --- Opción 4: Función para Agregar Juego ---
def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
    cod_upper = codigo.strip().upper()
    if cod_upper in juegos:
        return False
    
    # Mapea 's' a True y 'n' a False tal como pide el enunciado
    mp_bool = True if multiplayer.strip().lower() == 's' else False
    
    # Estructura exacta: [titulo, plataforma, genero, clasificacion, multiplayer, editor]
    juegos[cod_upper] = [titulo.strip(), plataforma.strip(), genero.strip(), clasificacion.strip().upper(), mp_bool, editor.strip()]
    inventario[cod_upper] = [precio, stock]
    return True


# --- Opción 5: Eliminar juego ---
def eliminar_juego(codigo):
    cod_upper = codigo.strip().upper()
    if cod_upper in juegos and cod_upper in inventario:
        del juegos[cod_upper]
        del inventario[cod_upper]
        return True
    return False


# ==========================================
# 3. PROGRAMA PRINCIPAL (MENÚ INTERACTIVO)
# ==========================================
while True:
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("=====================================")
    
    opcion = input("Ingrese opción: ").strip()
    
    if opcion == '1':
        plat = input("Ingrese plataforma a consultar: ")
        stock_plataforma(plat)
        
    elif opcion == '2':
        while True:
            try:
                p_min = int(input("Ingrese precio mínimo: "))
                p_max = int(input("Ingrese precio máximo: "))
                
                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                    busqueda_precio(p_min, p_max)
                    break
                else:
                    print("Error: Los valores deben ser mayores o iguales a 0 y el mínimo menor o igual al máximo.")
            except ValueError:
                print("Debe ingresar valores enteros")
                
    elif opcion == '3':
        while True:
            cod = input("Ingrese código del juego: ")
            
            try:
                n_precio = int(input("Ingrese nuevo precio: "))
                if n_precio <= 0:
                    print("El precio debe ser un entero positivo.")
                    continue
            except ValueError:
                print("Debe ingresar un valor entero para el precio.")
                continue
                
            if actualizar_precio(cod, n_precio):
                print("Precio actualizado")
            else:
                print("El código no existe")
                
            resp = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
            if resp != 's':
                break
                
    elif opcion == '4':
        cod = input("Ingrese código del juego: ")
        if not validar_codigo(cod):
            print("Error: Código inválido o ya existente.")
            continue
            
        tit = input("Ingrese título: ")
        if not validar_titulo(tit):
            print("Error: El título no puede estar vacío.")
            continue
            
        plat = input("Ingrese plataforma: ")
        if not validar_plataforma(plat):
            print("Error: La plataforma no puede estar vacía.")
            continue
            
        gen = input("Ingrese género: ")
        if not validar_genero(gen):
            print("Error: El género no puede estar vacío.")
            continue
            
        clas = input("Ingrese clasificación: ")
        if not validar_clasificacion(clas):
            print("Error: La clasificación debe ser E, T o M.")
            continue
            
        mult = input("¿Es multiplayer? (s/n): ")
        if not validar_multiplayer(mult):
            print("Error: Debe responder con 's' o 'n'.")
            continue
            
        edit = input("Ingrese editor: ")
        if not validar_editor(edit):
            print("Error: El editor no puede estar vacío.")
            continue
            
        try:
            prec = int(input("Ingrese precio: "))
            if not validar_precio(prec):
                print("Error: El precio debe ser un número entero mayor que cero.")
                continue
        except ValueError:
            print("Error: Debe ingresar un valor entero.")
            continue
            
        try:
            stk = int(input("Ingrese stock: "))
            if not validar_stock(stk):
                print("Error: El stock debe ser un número entero mayor o igual a cero.")
                continue
        except ValueError:
            print("Error: Debe ingresar un valor entero.")
            continue
            
        if agregar_juego(cod, tit, plat, gen, clas, mult, edit, prec, stk):
            print("Juego agregado")
        else:
            print("El código ya existe")
            
    elif opcion == '5':
        cod = input("Ingrese código del juego que desea eliminar: ")
        if eliminar_juego(cod):
            print("Juego eliminado")
        else:
            print("El código no existe")
            
    elif opcion == '6':
        print("Programa finalizado.")
        break
        
    else:
        print("Debe seleccionar una opción válida")