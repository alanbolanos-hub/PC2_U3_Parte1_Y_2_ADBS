#ADBS
class CuentaBancaria:
    def __init__(self, titular, saldo = 0):
        self.titular = titular
        self.__saldo = saldo

    def depositar(self, cantidad):
        self.__saldo += cantidad
        print(f'Deposito de {cantidad} reazalido')

    def retirar(self, cantidad):
        if cantidad <= self.__saldo:
            self.__saldo -= cantidad
            print(f'Retiro de {cantidad} reazalido')
        else:
            print('Saldo Insuficiente')

    def mostar_saldo(self):
        print(f'Saldo Disponible: {self.__saldo}')

cuenta = CuentaBancaria("Carlos", 100)
cuenta.depositar()
cuenta.retirar()
cuenta.mostar_saldo()