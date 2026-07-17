# Comentario

print("Meow meow")
'''
""" 
MEOW MEOW
MEOW MEOW
COMENTARIO 
"""

print()

### TIPOS DE DATOS ###
# En Pitón definir variables es mejor en minúscula y con guión bajo
texto_variable = "Variable de texto"
print(texto_variable)

entero_variable = 5
print(entero_variable)

double_variable = 5.25
print(double_variable)

boolean_variable = True
print(boolean_variable)

# Concatenación de variables en un print
print(texto_variable, ",", entero_variable, ",",  double_variable, ",", boolean_variable)
print()

# Creamos una variable que transforma un tipo de dato en otro
int_to_str = str(entero_variable)
print(int_to_str)
print(type(int_to_str))

# Imprime el número de caracteres que tiene la variable
print(len(texto_variable))
print()

# Varias variables en una misma línea
caca, culo, pedo, pis = "Chorizo", "Carpeta", 45, True
print("Tipo de caca:",caca)
print("Tipo de culo:",culo)
print("Número de pedos:",pedo)
print("Haciendo pis:",pis)
print()

# Variables que se rellenan con un input, te lo van pidiendo línea por línea
animal_type = input("Ingrese el tipo de animal:")
caca_type = input("Ingrese el tipo de caca:")
print("Mi animal es:",animal_type)
print("Hace cacas de tipo:",caca_type)
print()
# Puedes sobreescribir las variables definidas con otro tipo de dato
# No se pueden crear constantes


### OPERADORES ARITMÉTICOS ###
print(5 + 5) # Suma
print(5 - 5) # Resta
print(5 * 5) # Multiplicación
print(5 / 5) # División
print(5 % 5) # Módulo (Resto de la división)
print(5 ** 5) # Exponentes
print(5 // 5) # Raíces
print("Meow " + "meow" + "sita")
print("Meow " * 2)
print()

### OPERADORES COMPARATIVOS ###
print(5 > 5)
print(5 < 5)
print(5 == 5)
print(5 >= 5)
print(5 <= 5)
print(5 != 5)
print ("Abc" < "Def") # Ordenación alfabética
print()

### OPERADORES LÓGICOS ###
print(5 < 4 and 10 < 3)
print(5 > 3 or 10 < 3)
# not


### IMPRESIÓN EN LÍNEAS DIFERENTES ###
newline_string = "Esto es un salto\nde línea "
print(newline_string)
tab_string = " \tString con tabulación"
print(tab_string)
scape_string = "\tString\nescapado"
print(scape_string)
print()

### FORMATEO ###
mi_caca, mi_culo, mi_pedo = "Explosiva", "Culaso", 33
print("Mi caca es {}, mi culo es {} y me he tirado {} pedos".format(mi_caca, mi_culo, mi_pedo))
# Hay que poner las llaves y el .format para que lea los argumentos que tiene que meter en el hueco
print("Mi caca es %s, mi culo es %s y me he tirado %d pedos" %(mi_caca, mi_culo, mi_pedo))
# %s - String, %d - Int, %f - Float, %.number of digits - Float con decimales precisos
print(f"Mi caca es {mi_caca}, mi culo es {mi_culo} y me he tirado {mi_pedo} pedos")
# Inferencia de datos: se pone una f antes de la impresión e imprime las variables de los corchetes


# Desempaquetado de caracteres #
language = "pyth"
a, b, c, d = language # Te imprime un caracter por variable
print(a)
print(b)
print(c)
print(d)
# Curiosa la mondá
print()

# Divisiópn #
language_slice = language[1:3] # Te imprime las posiciones 1 y 3 de la cadena de texto
print(language_slice)

language_slice = language[1:] # Te imprime a partir la primera posición
print(language_slice)

language_slice = language[-2] # Te imprime la segunda empezando por el final
print(language_slice)

# Reverse #
reversed_language = language[::-1] # Lo imprime al revés (por alguna razón)
print(reversed_language)
print()

# Funciones #
print(language.capitalize()) # Pone la primera letra en mayúscula
print(language.upper()) # Pone to en mayúscula
print(language.count("o")) # Cuenta cuántos caracteres indicados tiene
print(language.isnumeric()) # Booleano que dice si es un número
print(language.lower()) # Pone to en minúscula
print(language.upper().isupper()) # Pone to en mayus y comprueba si está en mayúscula
print(language.startswith("o")) # Booleano que comprueba si empieza por la letra rara
print()
# etc...


### LISTAS ###
mi_lista = list()
mi_otra_lista = [23, 45, 11, 87, 11, 67, 81]

print(type(mi_lista))
print(mi_otra_lista)
print(type(mi_otra_lista))
print(len(mi_otra_lista))

mi_lista = [29, 'Meow meow', 77.7]
print(mi_lista)
print()

print(mi_otra_lista[3])
print(mi_otra_lista[-1]) # Imprime el último
print(mi_lista.count("Meow meow")) # Cuántos meow meow hay en la lista
print()

age, style, size = mi_lista # Asigna variables a cada cosa de la lista
print(style)
print()

# Funciones de las listas #
mi_lista.append('Awawa') # append - Añadir nuevos datos
print(mi_lista)

mi_lista.insert(1, "Muuuuu") # insert - Añadir nuevos datos a una posición concreta
print(mi_lista)

mi_lista.remove(29) # remove - Elimina un dato de la lista (el primer elemento de la lista que coincida)
print(mi_lista)

print(mi_lista.pop()) # pop - Elimina el último dato de la lista
print(mi_lista)

mi_pop = mi_lista.pop(2) # También le podemos indicar el dato de una posición dada o meterlo en una variable
print(mi_pop)
print(mi_lista)

mi_lista.append(mi_pop)
print(mi_lista)

# del mi_lista[2] # del - Así se elimina un elemento de la lista en una posición concreta
# mi_lista.clear() # clear - Elimina todos los elementos de la lista

mi_lista [0] = 69 # Sustituye el valor de una posición por otro valor
print(mi_lista)

mi_lista_nueva = mi_lista.copy() # copy - Hace una copia de la lista
print(mi_lista_nueva)

mi_lista.reverse() # reverse - Le da la vuelta a la lista
print(mi_lista)

# mi_lista.sort() # sort - Ordena la lista y se le puede indicar algún criterio (si tiene el mismo tipo de dato)
# print(mi_lista)

sublista = mi_lista[1:3] # Creo otra lista con algunos elementos de otra lista
print(sublista)
'''
### TUPLES ###
# Es una lista de valores inmutables (Es más seguro y preferible)
my_tuple = tuple()
My_other_tuple = ()
my_tuple = (69, "Meow meow", 77.7, "Awawa", 132)
print(my_tuple)
print(my_tuple[1])

print(my_tuple.count("Meow meow")) # count - Indica cuántos elementos hay de un dato
print(my_tuple.index(132)) # index - Indica en qué posición está un dato

### my_tuple[2] = 88.8 - NO SE PUEDEN SUSTITUIR, NI INSERTAR NI ELIMINAR DATOS ###

my_other_tuple = ("Caca", "Culo", "Pedo", "Pis")
print(my_other_tuple)

my_tuple_gordita = my_tuple + my_other_tuple # Se pueden crear un conjunto de tuplas
print(my_tuple_gordita)
print(type(my_tuple_gordita)) # Tipo tuple
print(my_tuple_gordita[2:5]) # Imprime los valores de los índices del 3 al 5

my_tuple = list(my_tuple) # Transformo una tupla en una lista
print(my_tuple)
print(type(my_tuple))

# del my_tuple - Elimina por completo la variable

### SETS ###