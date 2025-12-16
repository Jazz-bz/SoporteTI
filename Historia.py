#--Informe del curso---
nombre = input("¿Cual es su nombre? ")
profesion = input("¿Cual es el area en que se esta formando? ")
adjetivo1 = input("Si pudieras describir a tu compañero de clase con un solo adjetivo, ¿cuál sería? ")
adjetivo2 = input("Si pudieras describir a tu profesor de clase con un solo adjetivo, ¿cuál sería? ")
comida= input("¿Que se te anoja comer? ")
postre= input("¿Que postre te gusta? ")
emocion= input("¿Cómo te sientes? ")
informe= f"""
{nombre} ha comenzado hoy su primer curso de Generation.Se están formando como {profesion}.Su compañero les parecio muy {adjetivo1} pero su profesor era, cuando menos, {adjetivo2}.
Para comer comen {comida} y {postre} mientras repasan sus notas. Siente {emocion}, pero estan decididos a completar el curso."""
print(informe)

#---Historia---
comienzo=input("¿Listo para jugar? ")
print("\nBienvenido! Apartir de este momento, tu eres el autor de una historia llena de suspenso y comendia. Cada palabra que elijas cambiara el rumbo de los acontecimientos...Así que prepárate, porque la historia no existe hasta que tú la escribas\n")
personaje =input("¿Como se llama el personaje? ")
objeto1 =input("Imaginate que llevas algo en la mano,¿Qué es? ")
animal =input("Ingresa el nombre tu animal salvaje ") 
sonido= input("Ingresa el ultimo sonido que escuchaste: ")
primerparrafo= f"""Una mañana, {personaje} llegó a la oficina cargando un {objeto1}, como si fuera completamente normal. Todos en el departamento se quedaron viendo, especialmente cuando un {animal} salió de adentro haciendo {sonido} cada cinco segundos."""
print(primerparrafo)
personaje_secundario =input("Ingresa el primer nombre que se te venga a la mente: ")
accion =input("Ingresa un verbo: ")
aroma= input("Aroma que se te venga a la mente: ")
adje1= input("ingresa un adjetivo: ")
segundoparrafo= f"""En medio del caos, {personaje_secundario} decidió {accion} sobre las mesas, porque según él "ayuda a la productividad". El jefe, claramente confundido, solo pudo decir:
—¿Por qué todo huele a {aroma}? La situación se volvió aún más rara cuando la luz empezó a parpadear de forma {adje1} y el animal se apoderó del teclado gritando:
“SOY EL NUEVO LÍDER DE ESTE EQUIPO.”
El resto de la oficina… simplemente aceptó su destino."""
print(segundoparrafo)
