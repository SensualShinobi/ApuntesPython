# Comentario
''' print("Meow meow")

""" 
MEOW MEOW
MEOW MEOW
COMENTARIO 
"""

MEOW MEOW
MEOW MEOW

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
caca, culo, pedo, pis = "Chorizo", "Carpeta", int(45), True # Se puede indicar el tipo de dato si se quiere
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
'''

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

