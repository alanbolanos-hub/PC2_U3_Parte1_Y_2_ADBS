#ADBS

class CuentaBncaria:
    def __init__(self, saldo):
        self.__saldo = saldo

    def depositar(self, cantidad):
        self.__saldo += cantidad
        print("Deposito realizo correctamente")

    def consultar_saldo(self):
        return self.__saldo

cuenta = CuentaBncaria(1000)
cuenta.depositar(500)
print("saldo actual: ", cuenta.consultar_saldo())