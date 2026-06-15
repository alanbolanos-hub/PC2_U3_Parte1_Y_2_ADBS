# Definición de la clase Persona
class Persona:
    def __init__ (self, n, e):
        self.nombre = n # Asigna el nombre recibido
# Asigna la edad recibida

        self.edad = e

    def cumpleanos(self):
        self.edad += 1 # Incrementa la edad en 1

p = Persona(input("Ingrese nombre: "), int(input("Ingrese edad: ")))

# Llama dos veces al método cumpleaños para sumar 2 años
p. cumpleanos ()
p. cumpleanos ()

# Muestra el resultado con un mensaje bien formado
print(f"{p.nombre} cumple {p.edad} años")