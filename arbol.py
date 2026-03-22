import os
import csv


# Esta clase representa cada nodo del árbol.
# Cada nodo guarda un valor y dos referencias:
# una al hijo izquierdo y otra al hijo derecho.
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None


# En esta clase implemento todo el funcionamiento del
# Árbol Binario de Búsqueda (ABB).
class ArbolBinarioBusqueda:
    def __init__(self):
        # Al inicio el árbol está vacío, por eso la raíz es None.
        self.raiz = None

    # Con este método inserto un valor en el árbol.
    def insertar(self, valor):
        # Si el árbol está vacío, el primer valor se convierte en la raíz.
        if self.raiz is None:
            self.raiz = Nodo(valor)
        else:
            # Si ya existe una raíz, uso el método recursivo para ubicarlo.
            self._insertar_recursivo(self.raiz, valor)

    # Este método recursivo me ayuda a colocar el valor
    # en la posición correcta según las reglas del ABB.
    def _insertar_recursivo(self, nodo, valor):
        if valor < nodo.valor:
            # Si el valor es menor, lo coloco a la izquierda.
            if nodo.izquierda is None:
                nodo.izquierda = Nodo(valor)
            else:
                self._insertar_recursivo(nodo.izquierda, valor)
        elif valor > nodo.valor:
            # Si el valor es mayor, lo coloco a la derecha.
            if nodo.derecha is None:
                nodo.derecha = Nodo(valor)
            else:
                self._insertar_recursivo(nodo.derecha, valor)
        else:
            # Si el valor ya existe, no lo vuelvo a insertar.
            print(f"El valor {valor} ya existe en el árbol.")

    # Este método permite buscar un valor dentro del árbol.
    def buscar(self, valor):
        return self._buscar_recursivo(self.raiz, valor)

    # Aquí hago la búsqueda de manera recursiva.
    def _buscar_recursivo(self, nodo, valor):
        # Si llego a un nodo vacío, significa que no existe.
        if nodo is None:
            return False

        # Si encuentro el valor, retorno True.
        if valor == nodo.valor:
            return True

        # Si el valor es menor, sigo buscando por la izquierda.
        if valor < nodo.valor:
            return self._buscar_recursivo(nodo.izquierda, valor)

        # Si no, sigo buscando por la derecha.
        return self._buscar_recursivo(nodo.derecha, valor)

    # Este método elimina un valor del árbol.
    def eliminar(self, valor):
        self.raiz = self._eliminar_recursivo(self.raiz, valor)

    # Aquí realizo la eliminación considerando los 3 casos posibles.
    def _eliminar_recursivo(self, nodo, valor):
        if nodo is None:
            return nodo

        if valor < nodo.valor:
            nodo.izquierda = self._eliminar_recursivo(nodo.izquierda, valor)
        elif valor > nodo.valor:
            nodo.derecha = self._eliminar_recursivo(nodo.derecha, valor)
        else:
            # Caso 1: el nodo no tiene hijos.
            if nodo.izquierda is None and nodo.derecha is None:
                return None

            # Caso 2: el nodo solo tiene un hijo.
            if nodo.izquierda is None:
                return nodo.derecha
            if nodo.derecha is None:
                return nodo.izquierda

            # Caso 3: el nodo tiene dos hijos.
            # En este caso busco el sucesor inorden
            # (el menor valor del subárbol derecho).
            sucesor = self._minimo_valor(nodo.derecha)
            nodo.valor = sucesor.valor
            nodo.derecha = self._eliminar_recursivo(nodo.derecha, sucesor.valor)

        return nodo

    # Este método lo uso para encontrar el menor valor
    # dentro de un subárbol.
    def _minimo_valor(self, nodo):
        actual = nodo
        while actual.izquierda is not None:
            actual = actual.izquierda
        return actual

    # Este recorrido me devuelve los valores en inorden.
    # En un ABB esto devuelve los datos ordenados de menor a mayor.
    def inorden(self):
        elementos = []
        self._inorden_recursivo(self.raiz, elementos)
        return elementos

    def _inorden_recursivo(self, nodo, elementos):
        if nodo is not None:
            self._inorden_recursivo(nodo.izquierda, elementos)
            elementos.append(nodo.valor)
            self._inorden_recursivo(nodo.derecha, elementos)

    # Este método devuelve el recorrido preorden.
    def preorden(self):
        elementos = []
        self._preorden_recursivo(self.raiz, elementos)
        return elementos

    def _preorden_recursivo(self, nodo, elementos):
        if nodo is not None:
            elementos.append(nodo.valor)
            self._preorden_recursivo(nodo.izquierda, elementos)
            self._preorden_recursivo(nodo.derecha, elementos)

    # Este método devuelve el recorrido postorden.
    def postorden(self):
        elementos = []
        self._postorden_recursivo(self.raiz, elementos)
        return elementos

    def _postorden_recursivo(self, nodo, elementos):
        if nodo is not None:
            self._postorden_recursivo(nodo.izquierda, elementos)
            self._postorden_recursivo(nodo.derecha, elementos)
            elementos.append(nodo.valor)

    # Aquí convierto los valores del árbol a binario.
    # Para hacerlo, primero obtengo los valores con recorrido inorden.
    def convertir_a_binario(self):
        valores = self.inorden()
        return [bin(valor)[2:] for valor in valores]

    # Este método me sirve para verificar si el árbol está vacío.
    def esta_vacio(self):
        return self.raiz is None

    # Con este método muestro el recorrido inorden en pantalla.
    def mostrar_inorden(self):
        if self.esta_vacio():
            print("El árbol está vacío.")
        else:
            print("Recorrido inorden:", self.inorden())

    # Este método genera automáticamente un archivo .dot
    # para visualizar el árbol con Graphviz.
    def generar_graphviz(self, nombre_archivo="tree.dot"):
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            archivo.write("digraph ABB {\n")
            archivo.write("    node [shape=circle];\n")

            if self.raiz is None:
                archivo.write("\n")
            else:
                contador_nulos = [0]
                self._escribir_graphviz(self.raiz, archivo, contador_nulos)

            archivo.write("}\n")

        print(f"Archivo Graphviz generado correctamente: {nombre_archivo}")

    # Este método recorre el árbol y escribe las conexiones
    # entre nodos para que Graphviz pueda dibujarlo.
    def _escribir_graphviz(self, nodo, archivo, contador_nulos):
        if nodo.izquierda is not None:
            archivo.write(f'    "{nodo.valor}" -> "{nodo.izquierda.valor}";\n')
            self._escribir_graphviz(nodo.izquierda, archivo, contador_nulos)
        else:
            # Si no hay hijo izquierdo, agrego un nodo nulo
            # para que la estructura visual se vea completa.
            nombre_nulo = f"null{contador_nulos[0]}"
            contador_nulos[0] += 1
            archivo.write(f'    "{nombre_nulo}" [shape=point];\n')
            archivo.write(f'    "{nodo.valor}" -> "{nombre_nulo}";\n')

        if nodo.derecha is not None:
            archivo.write(f'    "{nodo.valor}" -> "{nodo.derecha.valor}";\n')
            self._escribir_graphviz(nodo.derecha, archivo, contador_nulos)
        else:
            # También agrego nodo nulo si no existe hijo derecho.
            nombre_nulo = f"null{contador_nulos[0]}"
            contador_nulos[0] += 1
            archivo.write(f'    "{nombre_nulo}" [shape=point];\n')
            archivo.write(f'    "{nodo.valor}" -> "{nombre_nulo}";\n')


# Esta función me ayuda a extraer números desde una línea de texto.
# Soporta valores separados por coma o punto y coma.
def extraer_numeros_desde_linea(linea):
    numeros = []
    partes = linea.replace(";", ",").split(",")

    for parte in partes:
        parte = parte.strip()
        if parte == "":
            continue
        try:
            numeros.append(int(parte))
        except ValueError:
            # Si algún dato no es número, simplemente lo ignoro.
            pass

    return numeros


# Esta función me permite cargar datos desde un archivo
# y agregarlos al árbol automáticamente.
def cargar_desde_archivo(ruta_archivo, arbol):
    if not os.path.exists(ruta_archivo):
        print("Error: el archivo no existe.")
        return

    extension = os.path.splitext(ruta_archivo)[1].lower()
    numeros_cargados = []

    try:
        if extension == ".csv":
            # Si el archivo es CSV, uso el módulo csv para leerlo.
            with open(ruta_archivo, mode="r", encoding="utf-8") as archivo:
                lector = csv.reader(archivo)
                for fila in lector:
                    for celda in fila:
                        try:
                            numeros_cargados.append(int(celda.strip()))
                        except ValueError:
                            pass

        elif extension == ".txt":
            # Si es TXT, leo línea por línea y extraigo los números.
            with open(ruta_archivo, mode="r", encoding="utf-8") as archivo:
                for linea in archivo:
                    numeros_cargados.extend(extraer_numeros_desde_linea(linea))
        else:
            print("Formato no soportado. Use archivos .csv o .txt")
            return

        if not numeros_cargados:
            print("No se encontraron números válidos en el archivo.")
            return

        # Inserto todos los números encontrados dentro del árbol.
        for numero in numeros_cargados:
            arbol.insertar(numero)

        print("Datos cargados correctamente al árbol.")
        print("Valores cargados:", numeros_cargados)

    except Exception as e:
        print(f"Ocurrió un error al leer el archivo: {e}")


# Esta función únicamente muestra el menú principal.
def mostrar_menu():
    print("\n" + "=" * 50)
    print("   ÁRBOL BINARIO DE BÚSQUEDA (ABB)")
    print("=" * 50)
    print("1. Insertar número")
    print("2. Buscar número")
    print("3. Eliminar número")
    print("4. Cargar desde archivo (.csv o .txt)")
    print("5. Mostrar recorrido inorden")
    print("6. Convertir árbol a binario")
    print("7. Generar archivo Graphviz (.dot)")
    print("8. Mostrar recorridos completos")
    print("9. Salir")
    print("=" * 50)


# Esta función la uso para validar que el usuario
# realmente ingrese un número entero.
def solicitar_entero(mensaje):
    while True:
        entrada = input(mensaje).strip()
        try:
            return int(entrada)
        except ValueError:
            print("Entrada no válida. Debe ingresar un número entero.")


# Esta es la función principal del programa.
# Aquí controlo el flujo del menú interactivo.
def main():
    arbol = ArbolBinarioBusqueda()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            numero = solicitar_entero("Ingrese el número a insertar: ")
            arbol.insertar(numero)
            print(f"Número {numero} insertado correctamente.")
            arbol.generar_graphviz()

        elif opcion == "2":
            numero = solicitar_entero("Ingrese el número a buscar: ")
            encontrado = arbol.buscar(numero)
            if encontrado:
                print(f"El número {numero} sí existe en el árbol.")
            else:
                print(f"El número {numero} no existe en el árbol.")

        elif opcion == "3":
            numero = solicitar_entero("Ingrese el número a eliminar: ")
            if arbol.buscar(numero):
                arbol.eliminar(numero)
                print(f"Número {numero} eliminado correctamente.")
                arbol.generar_graphviz()
            else:
                print(f"El número {numero} no existe en el árbol.")

        elif opcion == "4":
            ruta = input("Ingrese la ruta del archivo (.csv o .txt): ").strip().strip('"')
            cargar_desde_archivo(ruta, arbol)
            arbol.generar_graphviz()

        elif opcion == "5":
            arbol.mostrar_inorden()

        elif opcion == "6":
            if arbol.esta_vacio():
                print("El árbol está vacío.")
            else:
                binarios = arbol.convertir_a_binario()
                print("Valores del árbol en binario (según recorrido inorden):")
                print(binarios)

        elif opcion == "7":
            nombre = input("Ingrese el nombre del archivo Graphviz [tree.dot]: ").strip()
            if nombre == "":
                nombre = "tree.dot"
            arbol.generar_graphviz(nombre)

        elif opcion == "8":
            if arbol.esta_vacio():
                print("El árbol está vacío.")
            else:
                print("Recorrido inorden :", arbol.inorden())
                print("Recorrido preorden:", arbol.preorden())
                print("Recorrido postorden:", arbol.postorden())

        elif opcion == "9":
            print("Saliendo del programa...")
            break

        else:
            print("Opción no válida. Intente nuevamente.")


# Esta condición permite que el programa se ejecute
# solo cuando corro este archivo directamente.
if __name__ == "__main__":
    main()