# Generador de Matrices N-Dimensionales

Un script simple de Python para generar matrices (listas anidadas) de cualquier número de dimensiones de forma dinámica. Este proyecto es ideal para entender el poder de la recursividad en Python.

## Características

-   Genera matrices con un número arbitrario de dimensiones.
-   Permite especificar el tamaño de cada dimensión como un argumento separado.
-   Permite personalizar el valor de relleno para las celdas de la matriz.

---

## Instalación y Configuración

Para usar este script, sigue estos pasos para configurar el entorno local.

1.  **Clona o descarga el proyecto**

    Asegúrate de tener los archivos en una carpeta en tu máquina local.

2.  **Crea un entorno virtual**

    Navega a la carpeta del proyecto y ejecuta:
    ```bash
    python -m venv venv
    ```
    *(Nota: Puedes nombrar el entorno como prefieras, `venv` es solo una convención).*

3.  **Activa el entorno virtual**

    -   **En Windows (PowerShell):**
        ```powershell
        .\venv\Scripts\activate
        ```
    -   **En macOS/Linux:**
        ```bash
        source venv/bin/activate
        ```

---

## Uso

La función principal es `generator_matrix`, que se encuentra en el archivo `matriz.py`. Puedes importarla y usarla en otros scripts.

La función acepta cualquier número de enteros como argumentos, donde cada entero define el tamaño de una dimensión. Opcionalmente, puedes pasar el argumento `fill_value` para cambiar el '0' por defecto.

### Ejemplo

```python
from matriz import generator_matrix

# Crear una matriz de 2x3
matriz_2d = generator_matrix(2, 3)
# Salida: [['0', '0', '0'], ['0', '0', '0']]
print(matriz_2d)

# Crear una matriz de 2x2x3
matriz_3d = generator_matrix(2, 2, 3)
# Salida: [[['0', '0', '0'], ['0', '0', '0']], [['0', '0', '0'], ['0', '0', '0']]]
print(matriz_3d)

# Crear una matriz de 4x2 con un valor de relleno personalizado
matriz_personalizada = generator_matrix(4, 2, fill_value='*')
# Salida: [['*', '*'], ['*', '*'], ['*', '*'], ['*', '*']]
print(matriz_personalizada)
```

---

## Licencia

Este proyecto se proporciona sin licencia. Eres libre de usarlo, modificarlo y distribuirlo como desees para fines educativos o personales.