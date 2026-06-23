import random
import time
# ============================================================
# DESAFIO EN CLASES - Juego de Trivia por rondas con ranking
# FPY1101 - Fundamentos de Programacion
# PLANTILLA PARA EL ALUMNO
# ============================================================
#
# Completa las funciones marcadas con # TODO.
# Los comentarios "# INVESTIGA:" te dicen QUE buscar (no como hacerlo).
# El programa NO funcionara hasta que completes la logica.
# ============================================================

# INVESTIGA (1): el modulo random para elegir preguntas al azar.
#   Busca: "python modulo random", "python random sample".
#   Escribe aqui el import que necesitas para usar random.
# import ...

# Banco de preguntas precargado: LISTA DE DICCIONARIOS (no lo modifiques)
banco_preguntas = [
    {"pregunta": "Cual es la capital de Chile?", "respuesta": "Santiago"},
    {"pregunta": "Cuanto es 7 por 8?", "respuesta": "56"},
    {"pregunta": "Que palabra clave define una funcion en Python?", "respuesta": "def"},
    {"pregunta": "Cual es el simbolo del resto (modulo) en Python?", "respuesta": "%"},
    {"pregunta": "Que tipo de dato es 3.14?", "respuesta": "float"},
    {"pregunta": "Cuantos colores tiene el arcoiris?", "respuesta": "7"},
    {"pregunta": "Que funcion muestra texto en pantalla en Python?", "respuesta": "print"},
    {"pregunta": "Cual es el oceano que limita con Chile?", "respuesta": "Pacifico"},
]


def mostrar_pregunta(pregunta):
    print(pregunta['pregunta'])
    # Recibe un diccionario con clave 'pregunta' y la muestra al usuario.
    # TODO: imprime el texto de la pregunta (pregunta['pregunta']).


def normalizar(texto):
    return texto.lower().strip()
    # Debe retornar el texto en minusculas y sin espacios al inicio/fin.
    # INVESTIGA (2): metodos de string para normalizar.
    #   Busca: "python string lower", "python string strip".
    # TODO: retorna el texto ya normalizado.


def es_correcta(respuesta_usuario, respuesta_correcta):

    return normalizar(respuesta_usuario) == normalizar(respuesta_correcta)
    # Debe retornar True si las dos respuestas son iguales tras normalizar.
    # TODO: reusa normalizar() en ambos lados y compara con ==.


def jugar_ronda(jugador, banco, n):
    # 1. Elige n preguntas al azar del banco sin repetir
    banco_preguntas_ronda = random.sample(banco, n)
    puntaje = 0
    
    # 2. Recorre las preguntas elegidas con un for
    for pregunta in banco_preguntas_ronda:
        # 3. Mostrar pregunta, pedir input y validar
        mostrar_pregunta(pregunta)
        respuesta = input("Tu respuesta: ")
        
        if es_correcta(respuesta, pregunta['respuesta']):
            print("¡Correcto!")
            # 4. Suma 1 al puntaje por cada acierto
            puntaje += 1
        else:
            print(f"Incorrecto. La respuesta era: {pregunta['respuesta']}")
            
    # 5. RETORNA EL PUNTAJE (Fuera del for, alineado con el inicio del ciclo)
    return puntaje


def mostrar_ranking(jugadores):
    # Debe mostrar a los jugadores ordenados por puntaje de mayor a menor,
    # con su posicion, nombre, puntaje y porcentaje de aciertos.
    # INVESTIGA (3): ordenar con sorted usando key + reverse,
    #   y dar formato a un numero con dos decimales: f"{valor:.2f}".
    #   Busca: "python sorted key reverse", "python f-string 2 decimales".
    # TODO:
    #   1. ordena la lista de jugadores por su puntaje (mayor a menor)
    ranking = sorted(jugadores, key=lambda x: x['puntaje'], reverse=True)
    #   2. recorre los jugadores ordenados
    for i, n in enumerate(ranking, start=1):

        #   3. calcula el porcentaje = puntaje / preguntas * 100 (cuida dividir por 0)
        # CORREGIDO: n['preguntas'] en lugar de la lista completa
        porcentaje = (n['puntaje'] / n['preguntas'] * 100) if n['preguntas'] > 0 else 0
    #   4. muestra posicion, nombre, puntaje y porcentaje con :.2f
        print(f"{i}. {n['nombre']} | Puntaje: {n['puntaje']} | aciertos: {porcentaje:.2f}%")


def main():
    print("=== JUEGO DE TRIVIA POR RONDAS ===")
    preguntas_por_ronda = 5

    # Lectura protegida con try/except (ya resuelto, no lo cambies)
    try:
        cantidad_jugadores = int(input("Cuantos jugadores van a jugar? "))
    except ValueError:
        print("Entrada invalida. Se asume 1 jugador.")
        cantidad_jugadores = 1

    jugadores = []
    numero = 1
    while numero <= cantidad_jugadores:
        nombre = input(f"\nNombre del jugador {numero}: ")
        
        # TODO: llama a jugar_ronda(...) y guarda el puntaje en una variable
        # CORREGIDO: Se asigna a una variable
        puntaje_obtenido = jugar_ronda(nombre, banco_preguntas, preguntas_por_ronda)
        
        # TODO: agrega a la lista jugadores un dict con las claves 'nombre', 'puntaje' y 'preguntas'
    
        jugadores.append({
            'nombre': nombre,
            'puntaje': puntaje_obtenido,
            'preguntas': preguntas_por_ronda
        })
        
        numero = numero + 1

    mostrar_ranking(jugadores)
    print("\nGracias por jugar!")


main()