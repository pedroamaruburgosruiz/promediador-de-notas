import pyttsx3

#inicializar  motor
engine = pyttsx3.init()

#parametros
engine.setProperty("rate",150)
engine.setProperty("volume",0.9)

#seleccionar voz
voices = engine.getProperty("voices")

engine.setProperty("voices", voices[0].id)
#vocalizacio
engine.say("hola que tal")

engine.runAndWait()
