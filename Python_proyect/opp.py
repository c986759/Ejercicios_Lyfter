class CuentaBancaria:
    def __init__(self, titular, saldo_inicial):
        self.titular = titular
        # Validamos que no se cree una cuenta con saldo negativo
        self.__saldo = saldo_inicial if saldo_inicial >= 0 else 0
        self.__historial = [f"Apertura de cuenta con ${self.__saldo:.2f}"]

    def depositar(self, monto):
        if monto > 0:
            self.__saldo += monto
            self.__historial.append(f"Depósito: +${monto:.2f}")
            print(f"✅ Depósito exitoso. Nuevo saldo: ${self.__saldo:.2f}")
        else:
            print("❌ Error: El monto a depositar debe ser mayor a 0.")

    def retirar(self, monto):
        if 0 < monto <= self.__saldo:
            self.__saldo -= monto
            self.__historial.append(f"Retiro: -${monto:.2f}")
            print(f"✅ Retiro exitoso. Nuevo saldo: ${self.__saldo:.2f}")
        else:
            print("❌ Error: Fondos insuficientes o monto inválido.")

    def ver_saldo(self):
        return self.__saldo

    def mostrar_historial(self):
        print(f"\n--- Historial de {self.titular} ---")
        for movimiento in self.__historial:
            print(f" • {movimiento}")
        print(f"Saldo actual: ${self.__saldo:.2f}\n")


# --- PROGRAMA PRINCIPAL (INTERACTIVO) ---
def iniciar_banco():
    print("=== BIENVENIDO AL SISTEMA BANCARIO ===")
    nombre = input("Ingresa el nombre del titular de la cuenta: ")

    # Validamos que el saldo inicial sea un número válido
    while True:
        try:
            saldo_inicial = float(input("Ingresa el monto de apertura ($): "))
            if saldo_inicial < 0:
                print("El saldo inicial no puede ser negativo. Intenta de nuevo.")
                continue
            break
        except ValueError:
            print("Por favor, ingresa un número válido.")

    # Instanciamos (creamos) el objeto cuenta
    mi_cuenta = CuentaBancaria(nombre, saldo_inicial)
    print(f"\n🎉 ¡Cuenta creada con éxito para {mi_cuenta.titular}!")

    # Menú de operaciones
    while True:
        print("\n¿Qué operación deseas realizar?")
        print("1. Depositar dinero")
        print("2. Retirar dinero")
        print("3. Consultar saldo actual")
        print("4. Ver historial de movimientos")
        print("5. Salir")

        opcion = input("Elige una opción (1-5): ")

        if opcion == "1":
            try:
                monto = float(input("Monto a depositar: $"))
                mi_cuenta.depositar(monto)
            except ValueError:
                print("❌ Error: Ingresa un número válido.")

        elif opcion == "2":
            try:
                monto = float(input("Monto a retirar: $"))
                mi_cuenta.retirar(monto)
            except ValueError:
                print("❌ Error: Ingresa un número válido.")

        elif opcion == "3":
            print(
                f"\n💰 Saldo disponible de {mi_cuenta.titular}: ${mi_cuenta.ver_saldo():.2f}"
            )

        elif opcion == "4":
            mi_cuenta.mostrar_historial()

        elif opcion == "5":
            print("Gracias por usar el sistema. ¡Hasta luego!")
            break
        else:
            print("⚠️ Opción no válida. Elige entre 1 y 5.")


# Punto de entrada del programa
if __name__ == "__main__":
    iniciar_banco()
