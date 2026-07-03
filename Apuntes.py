# Comentario
print("Meow meow")

""" 
MEOW MEOW
MEOW MEOW
COMENTARIO 
"""
'''
MEOW MEOW
MEOW MEOW
'''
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
print(animal_type)
print(caca_type)

