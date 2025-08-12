import pyttsx3

def hablar(texto):
    #inicializar  motor
    engine = pyttsx3.init()

    #parametros
    engine.setProperty("rate",150)
    engine.setProperty("volume",0.9)

    #seleccionar voz
    voices = engine.getProperty("voices")

    engine.setProperty("voices", voices[0].id)
    #vocalizacio
    engine.say(texto)

    engine.runAndWait()

text_inicio = """"Hola bienvenido a tu aplicacion  de  promediacion de notas, introduce el numero de notas totales y a continuacion pon tus notas"""
suma = 0
notas = []
hablar(text_inicio)
hablar("ingrea el numero de notas")
numero_notas = int(input("ingresa el numero de notas: "))

for i in range(numero_notas):
    
    nota = float(input(f"NOTA {i + 1}:"))
    notas.append(nota)

hablar("procesando notas...")

if numero_notas > 1: 


    for i in range(numero_notas):
        #suma notas
        suma = suma + notas[i]

    promedio = suma / numero_notas    
    caso1 = f"tu promedio es{promedio}"
    hablar(caso1)
    print(caso1)
    hablar("gracias y feliz dia")
elif numero_notas == 1:

    promedio = notas[0]
    caso2 = f"tu promedio es{promedio}"
    hablar(caso2)
    print(caso2)
    hablar("gracias y feliz dia")
