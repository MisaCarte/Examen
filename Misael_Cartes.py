juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate']
}
inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2]
}
def stock_plataforma(plataforma):
    """Opción 1: Calcula y muestra el stock acumulado por la plataforma (Case-insensitive)."""
    total_stock = 0
    plataforma_buscar = plataforma.strip().lower()
    for codigo, datos in juegos.items():
        if datos[1].lower() == plataforma_buscar:
            if codigo in inventario:
                total_stock += inventario[codigo][1]
    print(f"El total de stock disponibles es: {total_stock}")
def busqueda_precio(p_min, p_max):
    """Opción 2: Buscar juegos dentro de un rango de precio con stock disponible y este los ordena."""
    resultados = []
    for codigo, datos_inv in inventario.items():
        precio = datos_inv[0]
        stock = datos_inv[1]
        if p_min <= precio <= p_max and stock > 0:
            if codigo in juegos:
                titulo = juegos[codigo][0]
                resultados.append(f"{titulo}--{codigo}")       
    if resultados:
        resultados.sort()
        print(f"Los juegos encontrados son: {resultados}")
    else:
        print("No hay juegos en ese rango de precios.")
def actualizar_precio(codigo, nuevo_precio):
    """Opción 3: Actualiza el precio de un juego existente (Case-insensitive)."""
    codigo_upper = codigo.strip().upper()
    if codigo_upper in inventario:
        inventario[codigo_upper][0] = nuevo_precio
        return True
    return False
def eliminar_juego(codigo):
    """Opción 5: Elimina un juego de ambos diccionarios (Case-insensitive)."""
    codigo_upper = codigo.strip().upper()
    if codigo_upper in juegos and codigo_upper in inventario:
        del juegos[codigo_upper]
        del inventario[codigo_upper]
        return True
    return False
def validar_codigo(codigo):
    cod = codigo.strip().upper()
    if cod == "" or cod in juegos:
        return False
    return True
def validar_titulo(titulo):
    return titulo.strip() != ""
def validar_plataforma(plataforma):
    return plataforma.strip() != ""
def validar_genero(genero):
    return genero.strip() != ""
def validar_clasificacion(clasificacion):
    return clasificacion.strip().upper() in ['E', 'T', 'M']
def validar_multiplayer(mp):
    return mp.strip().lower() in ['s', 'n']
def vaidar_editor(editor):
    return editor.strip() != ""
def validar_precio(precio):
    try:
        val = int(precio)
        return val > 0
    except ValueError:
        return False
def validar_stock(stock):
    try:
        val = int(stock)
        return val >= 0
    except ValueError:
        return False
def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
    """Registra el juego en ambos diccionarios si el código no existe."""
    codigo_upper = codigo.strip().upper()
    if codigo_upper in juegos:
        return False
    mp_bool = True if multiplayer.strip().lower() == 's' else False
    juegos[codigo_upper] = [
        titulo.strip(), 
        plataforma.strip(), 
        genero.strip(), 
        clasificacion.strip().upper(), 
        mp_bool, 
        editor.strip()
    ]
    inventario[codigo_upper] = [int(precio), int(stock)]
    return True
def menu_principal():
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
                        print("Asegúrese de que los valores sean positivos y el mínimo sea menor o igual al máximo.")
                except ValueError:
                    print("Debe ingresar valores enteros")           
        elif opcion == '3':
            while True:
                cod = input("Ingrese código del juego: ")
                try:
                    nuevo_p = int(input("Ingrese nuevo precio: "))
                    if nuevo_p > 0:
                        if actualizar_precio(cod, nuevo_p):
                            print("Precio actualizado")
                        else:
                            print("El código no existe")
                    else:
                        print("El precio debe ser un número entero positivo.")
                except ValueError:
                    print("Debe ingresar un valor entero válido para el precio.")
                resp = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                if resp == 'n':
                    break    
        elif opcion == '4':
            cod = input("Ingrese código del juego: ")
            if not validar_codigo(cod):
                print("Error: Código vacío o ya existente en el sistema.")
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
            clas = input("Ingrese clasificación (E, T, M): ")
            if not validar_clasificacion(clas):
                print("Error: Clasificación inválida. Debe ser E, T o M.")
                continue    
            mult = input("¿Es multiplayer? (s/n): ")
            if not validar_multiplayer(mult):
                print("Error: Entrada inválida para multiplayer. Debe ser 's' o 'n'.")
                continue
            edit = input("Ingrese editor: ")
            if not validar_editor(edit):
                print("Error: El editor no puede estar vacío.")
                continue
            prec = input("Ingrese precio: ")
            if not validar_precio(prec):
                print("Error: El precio debe ser un entero mayor a cero.")
                continue
            stk = input("Ingrese stock: ")
            if not validar_stock(stk):
                print("Error: El stock debe ser un entero mayor o igual a cero.")
                continue
            if agregar_juego(cod, tit, plat, gen, clas, mult, edit, prec, stk):
                print("Juego agregado")
            else:
                print("El código ya existe")
        elif opcion == '5':
            cod = input("Ingrese código del juego: ")
            if eliminar_juego(cod):
                print("Juego eliminado")
            else:
                print("El código no existe")
        elif opcion == '6':
            print("Programa finalizado.")
            break
        else:
            print("Debe seleccionar una opción válida")
if __name__ == "__main__":
    menu_principal()