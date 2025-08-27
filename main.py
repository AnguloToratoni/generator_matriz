import matriz as m
import functions.integral_calculator as ic


if __name__ == "__main__":
    # Ejemplo de uso de la función de integración
    print(ic.IntegralCalculator().calculate("5x^3"))
    print(ic.IntegralCalculator().calculate("x^2"))
    print(ic.IntegralCalculator().calculate("-x"))
    print(ic.IntegralCalculator().calculate("x"))
    print(ic.IntegralCalculator().calculate("10"))
    print(ic.IntegralCalculator().calculate("-4"))
    print(ic.IntegralCalculator().calculate("sin"))
    print(ic.IntegralCalculator().calculate("cos"))
    print(ic.IntegralCalculator().calculate("tan"))
    print(ic.IntegralCalculator().calculate("sec^2"))
    print(ic.IntegralCalculator().calculate("asd3"))
    print(ic.IntegralCalculator().calculate("3x^2"))
    
    # Ejemplo de uso de la función de generación de matrices
    matriz_2d = m.generator_matriz(2, 3)
    matriz_3d = m.generator_matriz(2, 2, 3)
    matriz_personalizada = m.generator_matriz(4, 2, fill_value='*')
    
    print(matriz_2d)
    print(matriz_3d)
    print(matriz_personalizada)	
    
