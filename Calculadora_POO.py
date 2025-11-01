class Calculadora:
    def __init__(self):
        self._historial = []  # Registro de operaciones realizadas

    def ver_historial(self):
        """Muestra el historial de operaciones realizadas."""
        if not self._historial:
            print("No hay operaciones registradas.")
        else:
            print("\n--- HISTORIAL DE OPERACIONES ---")
            for op in self._historial:
                print(op)

    def agregar_a_historial(self, operacion):
        """Agrega una operacion al historial."""
        self._historial.append(operacion)

    def evaluar_expresion(self, expresion):
        """Evalúa una expresión matemática con múltiples operadores."""
        import re

        # Validar caracteres permitidos
        if not re.match(r'^[\d+\-*/^().\s]+$', expresion):
            return "Error: expresión contiene caracteres no válidos."

        # Reemplazar ^ por ** para potencia (sintaxis de Python)
        expresion = expresion.replace('^', '**')

        try:
            resultado = eval(expresion, {"__builtins__": None}, {})
            self.agregar_a_historial(f"{expresion} = {resultado}")
            return resultado
        except ZeroDivisionError:
            return "Error: No se puede dividir entre cero."
        except Exception:
            return "Error: Expresión no válida."
