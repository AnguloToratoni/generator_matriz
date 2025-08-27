import re



class IntegralCalculator:
    """
    A class to calculate indefinite integrals of simple polynomial and trigonometric functions.
    """
    # El constructor __init__ no es necesario para esta clase, ya que no necesita
    # un estado inicial complejo. La lógica de cálculo pertenece a un método.
    
    # Nota: El diccionario trigonométrico original tenía integrales incorrectas (las mezclaba con derivadas).
    # Este diccionario ha sido corregido con las integrales apropiadas.
    _TRIG_INTEGRALS = {
        # Claves en español e inglés para funciones básicas
        'sen': '-cos(x) + C', 'sin': '-cos(x) + C',
        'cos': 'sin(x) + C',
        'tan': 'ln|sec(x)| + C',
        'sec': 'ln|sec(x) + tan(x)| + C',
        'csc': 'ln|csc(x) - cot(x)| + C',
        'cot': 'ln|sin(x)| + C',
        # Integrales comunes que a menudo se memorizan
        'sec^2': 'tan(x) + C',
        'csc^2': '-cot(x) + C',
        'sectan': 'sec(x) + C',
        'csccot': '-csc(x) + C',
    }

    _DOCUMENTATION = {
        'es': {
                'description': "\nCalcula la integral indefinida de una función simple.\n",
                'parameters': {
                'a': "Función matemática en forma de cadena (e.g., '5x^3', 'cos', '10').\n"
                },
                'returns': "La integral indefinida de la función dada.\n"
        },
        'en': {
                'description': "\nCalculates the indefinite integral of a simple function.\n",
                'parameters': {
                'a': "Mathematical function as a string (e.g., '5x^3', 'cos', '10').\n"
                },
                'returns': "The indefinite integral of the given function.\n"
        },
        'pt': {
                'description': "\nCalcula a integral indefinida de uma função simples.\n",
                'parameters': {
                'a': "Função matemática em forma de string (e.g., '5x^3', 'cos', '10').\n"
                },
                'returns': "A integral indefinida da função dada.\n"
        },
        'fr': {
                'description': "\nCalcule l'intégrale indéfinie d'une fonction simple.\n",
                'parameters': {
                'a': "Fonction mathématique sous forme de chaîne (e.g., '5x^3', 'cos', '10').\n"
                },
                'returns': "L'intégrale indéfinie de la fonction donnée.\n"
        },
        'ch': {
                'description': "\n计算简单函数的无穷积分。\n",
                'parameters': {
                'a': "函数的数学表达式（例如，'5x^3', 'cos', '10'）。\n"
                },
                'returns': "给定函数的无穷积分。\n"
        }
    }
    
    
    def calculate(self, function_str):
        # This function calculates the definite integral of a given function
        a = function_str.strip().lower().replace(" ", "").replace("(x)", "") # Normalizar entrada

        # 1. Comprobar si es una función trigonométrica conocida
        if a in self._TRIG_INTEGRALS:
            return self._TRIG_INTEGRALS[a]

        try:
            # Caso: ax^n (e.g., 5x^3, x^2, -3x^4)
            match = re.fullmatch(r'(-?\d*)x\^(\d+)', a)
            if match:
                coeff_str, power_str = match.groups()
                coeff = int(coeff_str) if coeff_str not in ['', '-'] else (-1 if coeff_str == '-' else 1)
                power = int(power_str)
                
                new_power = power + 1
                # Simplificar coeficiente si divide a la nueva potencia
                if coeff % new_power == 0:
                    new_coeff = coeff // new_power
                    if new_coeff == 1:
                        return f"x^{new_power} + C"
                    elif new_coeff == -1:
                        return f"-x^{new_power} + C"
                    return f"{new_coeff}x^{new_power} + C"
                
                return f"({coeff}/{new_power})x^{new_power} + C"

            # Caso: ax (e.g., 3x, x, -5x)
            match = re.fullmatch(r'(-?\d*)x', a)
            if match:
                coeff_str = match.groups()[0]
                coeff = int(coeff_str) if coeff_str not in ['', '-'] else (-1 if coeff_str == '-' else 1)
                if coeff % 2 == 0:
                    return f"{coeff // 2}x^2 + C"
                return f"({coeff}/2)x^2 + C"

            # Caso: constante (e.g., 5, -10)
            if a.lstrip('-').isdigit():
                coeff = int(a)
                if coeff == 0:
                    return "C"
                return f"{coeff}x + C"

            return "Función no soportada. Por favor, ingrese una función simple como '5x^2', 'cos' o '7'."

        except (ValueError, TypeError) as e:
            return f"Entrada inválida. Por favor, ingrese una función válida. Error: {e}"

    def s_lang(self):
        selected_language = input("Selected language (en, es, pt, fr, ch): ")
        
        if selected_language not in ['en', 'es', 'pt', 'fr','ch']:
            print("Invalid language. Please select one of the following: en, es, pt, fr")
            calculator.s_lang()
        else:
            return calculator.display_docs(selected_language)

    def display_docs(self, lang):
        if lang in self._DOCUMENTATION:
            doc = self._DOCUMENTATION[lang]
            print(doc['description'])
            print(doc['parameters']['a'])
            print(doc['returns'])
        else:
            print("Invalid language selected.")



# --- Main execution block for testing ---
if __name__ == "__main__":
    calculator = IntegralCalculator() # Se crea UNA SOLA instancia de la calculadora
    calculator.s_lang()  # Cambiar según se desee: 'en', 'es', 'pt', 'fr', 'ch'
    test_cases = ['5x^3', 'x^2', '-x', 'x', '10', '-4', 'sin', 'cos', 'tan', 'sec^2', 'asd3', '3x^2']
    for test in test_cases:
        # Se reutiliza el mismo objeto para calcular múltiples integrales
        print(f"La integral de '{test}' es: {calculator.calculate(test)}")
