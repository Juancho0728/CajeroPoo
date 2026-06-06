class Cajero:
    def __init__(self, titular, saldo_inicial):
        self.titular = titular
        self.saldo = saldo_inicial

    def consultar_saldo(self):
        print(f"\nSaldo disponible: ${self.saldo:,0f}")

    def depositar(self,):
      monto = float(input("Ingrese el monto a depositar: "))

        if monto <= 0:
          self.saldo += monto
            print(f"Depósito realizado correctamente.")
    def retirar_dinero(self, cantidad):
        if cantidad > self.saldo:
            print("Fondos insuficientes.")
        else:
            self.saldo -= cantidad
            print(f"Has retirado {cantidad}. Saldo restante: {self.saldo}")

    

   