def generator_matriz(*args, fill_value = '0'):

    if not args:
        return []
 
    if len(args) == 1:
        return [fill_value] * args[0]
    
    
    if not all(isinstance(d, int) and d >= 0 for d in args):
        print('Error, todos los argumentos tienen que ser enteros y ser mayores o iguales a 0')
        return []

    
    rest_args = args[1:]
    first_arg = args[0]
    return [generator_matriz(*rest_args, fill_value = fill_value) for _ in range(first_arg)]

