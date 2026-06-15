#ADBS
from socket import send_fds


class CuentaBancaria:
    def __init__(self, saldo):
        self.__saldo = saldo

    def Monstrar_saldo(self):
        print(self.__saldo)