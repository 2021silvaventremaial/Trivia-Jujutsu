from flask import Flask, render_template, request, session, redirect
from random import shuffle

app = Flask(__name__)
app.secret_key = "clave_secreta_jujutsu"
preguntas = [("¿Cuál es la ventaja principal que ofrece la expansión de dominio moderna?", ["Muerte segura", "Impacto seguro", "Incremento de poder maldito"], "Impacto seguro"),
            ("¿Cuál es la técnica maldita de Gojo Satoru?", ["Seis Ojos", "Vacío Infinito", "Infinito", "Todas son correctas"], "Todas son correctas"),
            ("¿En qué año se lanzó el primer tomo de Jujutsu Kaisen?", ["1892", "2016", "2017", "2018"], "2018"),
            ("¿De qué grado es el hechicero Suguru Geto?", ["Grado especial", "Grado 1", "Grado 2", "Grado permanente"], "Grado especial"),
            ("¿Cuál es el nombre de la maldición que posee el cuerpo de Itadori?", ["Ryōmen Sukuna", "Rika Orimoto", "Sasuke Uchiha", "Gojo Satoru"], "Ryōmen Sukuna"),
            ("¿Cuál es el punto de quiebre de Geto?", ["Muerte de Haibara", "Muerte de Riko Amanai", "El maltrato hacia de Mimiko y Nanako", "Todas son correctas"], "Todas son correctas"),
            ("¿Cuál es el nombre del asesino contratado para matar al cuerpo de plasma estelar?", ["Toji Fushiguro", "Shiu Kong", "Naruto Uzumaki", "Naoya Zen'in"], "Toji Fushiguro"),
            ("¿Por qué Itadori decide convertirse en hechicero?", ["Por la última voluntad de su abuelo", "Petición de Gojo Satoru", "Por ambición", "Por obligacíon"], "Por la última voluntad de su abuelo"),
            ("¿De qué clan forman parte Maki y Mai?", ["Clan Gojo", "Clan Inumaki", "Clan Zen'in", "Clan Kamo"], "Clan Zen'in"),
            ("¿Cómo funciona la restricción celestial de Mechamaru?", ["Gran cantidad de energía maldita a cambio de un cuerpo limitado", "Poder físico extremo a cambio de cero energía maldita", "No tiene una restricción celestial"], "Gran cantidad de energía maldita a cambio de un cuerpo limitado")
            ]
@app.route('/')
def inicio():
    session['puntaje'] = 0
    session['pregunta_actual'] = 0
    return render_template('index.html')
@app.route('/juego', methods=['GET', 'POST'])
def juego():
    indice = session.get('pregunta_actual', 0)
    if indice >= len(preguntas):
        return redirect('/resultado')
    pregunta, opciones, correcta = preguntas[indice]
    if request.method == 'POST':
        respuesta_usuario = request.form.get('opcion')
        if respuesta_usuario == correcta:
            session['puntaje'] += 1 
        session['pregunta_actual'] += 1
        return redirect('/juego')
    opciones_mezcladas = opciones[:]
    shuffle(opciones_mezcladas)
    return render_template('juego.html', pregunta=pregunta, opciones=opciones_mezcladas, numero=indice + 1)
@app.route('/resultado')
def resultado():
    puntaje = session.get('puntaje', 0)
    total = len(preguntas)
    return render_template('resultado.html', puntaje=puntaje, total=total)
if __name__ == '__main__':
    app.run(debug=True)