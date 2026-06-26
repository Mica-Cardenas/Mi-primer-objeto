"""
Ejercicio 1: Mi primer objeto
-------------------------------
Objetivo: completar la clase Mascota para practicar los conceptos
de clase, objeto, atributo y método.

Instrucciones:
1. Completar el método __init__ para que guarde nombre, especie y edad.
2. Completar el método saludar() para que imprima un mensaje usando
   los atributos de la mascota.
3. Completar el método cumplir_anios() para que sume 1 a la edad
   e imprima un mensaje avisando el cambio.
4. Al final del archivo, crear DOS objetos distintos de la clase
   Mascota y probar sus métodos.
"""


class Perro:
    def __init__(self, nombre, especie, edad):
        # TODO: completar los atributos usando los parámetros
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        pass

    def saludar(self):
        # TODO: imprimir algo como:
        print(f"Hola, soy {self.nombre}. Soy un {self.especie} y tengo {self.edad} años.")
        pass

    def cumplir_anios(self):
        # TODO: sumar 1 a self.edad
        self.edad += 1
        print(f"¡{self.nombre} cumplió años! Ahora tiene {self.edad} años.")
        pass


# ----------------------------------------------------
# Zona de pruebas: creá tus objetos acá abajo
# ----------------------------------------------------

# Ejemplo (descomentar y completar):
Morita = Perro ("Morita","Shih Tzu", 3)
Morita.saludar()
Morita.cumplir_anios()

Pancho = Perro("Pancho","Perro salchicha", 11)
Pancho.saludar()
Pancho.cumplir_anios()

Copito = Perro("Copito","Caniche", 17)
Copito.saludar()
Copito.cumplir_anios()