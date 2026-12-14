def menu():
    print('\n======= MENU PRINCIPAL ========')
    print('1.- Copias por genero')
    print('2.- Busqueda de albumes por rango de precio')
    print('3.- Actualizar precio de album')
    print('4.- Agregar album')
    print('5.- Eliminar album')
    print('6.- Salir')
    print('================================')


def leer_opcion():
    try:
        opcion = int(input('Ingrese una opcion del menu (1-6): '))
        if opcion < 1 or opcion > 6:
            print('Debe ingresar una opcion entre 1 y 6')
            return None
        return opcion
    except ValueError:
        print('Debe ingresar un numero entero valido')
        return None


def copias_genero(albumes, catalogo):
    genero = input('¿Cual es el genero musical que desea buscar? ').lower()

    encontrado = False

    for codigo in albumes:
        if albumes[codigo][2].lower() == genero:
            print('Album:', albumes[codigo][0])
            print('Genero:', albumes[codigo][2])
            print('Copias disponibles:', catalogo[codigo][1])
            encontrado = True

    if not encontrado:
        print('No se encontraron albumes de ese genero')


def busqueda_precio(catalogo, albumes):
    try:
        precio_min = int(input('Ingrese su precio minimo: '))
        precio_max = int(input('Ingrese su precio maximo: '))

        if precio_min > precio_max:
            print('El precio minimo no puede ser mayor al maximo')
            return

        encontrado = False

        for codigo in catalogo:
            precio = catalogo[codigo][0]

            if precio_min <= precio <= precio_max:
                print('\nCodigo:', codigo)
                print('Album:', albumes[codigo][0])
                print('Precio:', precio)
                encontrado = True

        if not encontrado:
            print('No hay albumes en ese rango de precios')

    except ValueError:
        print('Debe ingresar un numero entero valido')


def busca_codigo(diccionario, codigo):
    if codigo in diccionario:
        return True
    else:
        return False


def actualizar_precio(catalogo):
    codigo = input('Ingrese el codigo del album: ').upper()

    if busca_codigo(catalogo, codigo):
        try:
            nuevo_precio = int(
                input('Ingrese el nuevo precio: ')
            )

            if nuevo_precio < 0:
                print('El precio no puede ser negativo, tiene que ser un numero postivo')
                return

            catalogo[codigo][0] = nuevo_precio
            print('Precio actualizado correctamente')

        except ValueError:
            print('Debe ingresar un numero entero valido')

    else:
        print('El codigo escrito no existe')


def agregar_album(albumes, catalogo):
    codigo = input('Ingrese el codigo del album: ').upper()

    if codigo in albumes:  
        print('Este codigo no existe')
        return

    try:
        nombre = input('Ingrese el nombre del album: ').strip().capitalize()
        artista = input('Ingrese el artista: ').strip().capitalize()
        genero = input('Ingrese el genero musical de su album: ').strip().capitalize()
        anio = int(input('Ingrese el año de lanzamiento: '))
        sello = input('Ingrese el sello discografico: ').strip().capitalize()
        precio = int(input('Ingrese el precio: '))
        copias = int(input('Ingrese la cantidad de copias: '))
        
        if precio < 0 or copias < 0 or anio < 0:
            print('Los valores numericos no pueden ser negativos, tiene que ingresar un numero entero')
            return

        disponible = copias > 0

        albumes[codigo] = [
            nombre, artista, genero, anio, sello, disponible
        ]

        catalogo[codigo] = [precio, copias]

        print('Album agregado correctamente')

    except ValueError:
        print('Debe ingresar valores numericos validos')


def eliminar_album(albumes, catalogo):
    codigo = input('Ingrese el codigo del album que desea eliminar: ').upper()

    if busca_codigo(albumes, codigo):
        del albumes[codigo]
        del catalogo[codigo]
        print('Album eliminado correctamente')
    else:
        print('El codigo no existe')


albumes = {
    'AL001': ['Tierra y Mar', 'Los portenios', 'rock', 2018, 'SonidoSur', True],
    'AL002': ['Noche Eterna', 'Dark Room', 'metal', 2020, 'NightLabel', False],
    'AL003': ['PoP Hits 2022', 'Varios', 'pop', 2022, 'GlobalBeats', False],
    'AL004': ['Alma latina', 'C.Reyes', 'salsa', 2019, 'RitmoVivo', True],
    'AL005': ['Jazz en casa', 'The blue trio', 'jazz', 2021, 'BlueNote', False],
    'AL006': ['Electronica 5.0', 'Dj Phantom', 'electronica', 2023, 'Wavesound', False]
}

catalogo = {
    'AL001': [9990, 8],
    'AL002': [11990, 0],
    'AL003': [7990, 15],
    'AL004': [9990, 4],
    'AL005': [13990, 2],
    'AL006': [8990, 7]
}



while True:
    menu()
    opcion = leer_opcion()

    if opcion == 1:
        copias_genero(albumes, catalogo)

    elif opcion == 2:
        busqueda_precio(catalogo, albumes)

    elif opcion == 3:
        actualizar_precio(catalogo)

    elif opcion == 4:
        agregar_album(albumes, catalogo)

    elif opcion == 5:
        eliminar_album(albumes, catalogo)

    elif opcion == 6:
        print('Programa Finlizado. ')
        break