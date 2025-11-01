from Calculadora_POO import Calculadora

def main():
    calc = Calculadora()
    print("***** Calculadora avanzada con múltiples operadores ***")
    print("Soporta combinaciones como: 2 + 3 * 4 - 5 / 2 ^ 2")
    print("Escribe 'salir' para terminar o 'historial' para ver operaciones anteriores.\n")

    while True:
        entrada = input("Ingresa la operación: ").strip()

        if entrada.lower() == "salir":
            print("Saliendo del programa...")
            break

        if entrada.lower() == "historial":
            calc.ver_historial()
            continue

        resultado = calc.evaluar_expresion(entrada)
        print(f"Resultado: {resultado}\n")


if __name__ == "__main__":
    main()
