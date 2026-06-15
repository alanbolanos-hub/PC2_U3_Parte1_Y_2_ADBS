class Calculadora():
    def __ini__ (self, num1, num2):
        self ._num1 = num1 # Almacena el primer numero
        self ._num2 = num2 # Almacena el segundo numero

    def suma(self):
        resultado = self ._num1 + self ._num2 # Suma los dos números
        print(f"El resultado de la suma es: {self ._num1} + {self ._num2} = {resultado}")

    def resta(self):
        resultado = self ._num1 - self ._num2 # Resta los dos numeros
        print(f"El resultado de la resta es: {self ._num1} - {self ._num2} = {resultado}")

    def division(self):
        resultado = self ._num1 // self ._num2 # División entera
        print(f"El resultado de la division es: {self ._num1} // {self ._num2} = {resultado}")

    def multiplicacion(self):
        resultado = self ._num1 * self ._num2 # Multiplica los dos números
        print(f"El resultado de la multiplicación es: {self ._num1} * {self ._num2} = {resultado}")

operacion = Calculadora(num1=20, num2=10)
operacion.suma()


operacion = Calculadora(num1=30, num2=40)
operacion.resta()


operacion = Calculadora(num1=10, num2=2)
operacion.division()


operacion = Calculadora(num1=2, num2=14)
operacion.multiplicacion()
