# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
# CURSO: FUNDAMENTOS DE PROGRAMACION
# FASE 5 - EVALUACION FINAL POA
# PROBLEMA 1: CLASIFICACION DEL COMPROMISO DE CLIENTES

# 1. Matriz de datos de las sesiones
# Cada fila contiene: ID, duracion en segundos y numero de clics

sesiones = [
    [101, 200, 12],
    [102, 40, 5],
    [103, 120, 6],
    [104, 250, 2],
    [105, 190, 10]
]

# 2. Funcion para clasificar el compromiso

def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"

# 3. Generacion del informe

print("\n==========================================")
print("     INFORME DE COMPROMISO DE CLIENTES")
print("==========================================")

for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print("\nID del cliente:", id_cliente)
    print("Duracion de la sesion:", duracion, "segundos")
    print("Numero de clics:", clics)
    print("Nivel de compromiso:", clasificacion)
    print("------------------------------------------")

print("\nFIN DEL INFORME")