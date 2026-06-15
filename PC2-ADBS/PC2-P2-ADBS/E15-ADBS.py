#ADBS

class Alumno:
    def __init__(self, nombre, nota1, nota2):
        self.nombre = nombre
        self.nota1 = nota1
        self.nota2 = nota2

    def Mostrar_promedio(self):
        promedio = (self.nota1 + self.nota2) / 2
        return promedio

alumno1 = Alumno("Carlos", 80, 90)
print("Promedio:", alumno1.Mostrar_promedio())