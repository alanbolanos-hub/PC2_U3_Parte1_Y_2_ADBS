#ADBS

class Animal:
    def sonido(self):
        return "sonido generico"

class Perro(Animal):
    def sonido(self):
        return  "Guau"

mi_perro = Perro()
print(mi_perro.sonido())