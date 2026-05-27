from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Guardar datos en txt
def guardar_datos(ciclo, produccion, merma, transporte, perdida):
    with open("datos.txt", "a") as archivo:
        archivo.write(f"{ciclo},{produccion},{merma},{transporte},{perdida}\n")

# Leer datos
def leer_datos():
    datos = []
    try:
        with open("datos.txt", "r") as archivo:
            for linea in archivo:
                ciclo, prod, merma, trans, perdida = linea.strip().split(",")
                datos.append({
                    "ciclo": int(ciclo),
                    "produccion": float(prod),
                    "merma": float(merma),
                    "transporte": float(trans),
                    "perdida": float(perdida)
                })
    except:
        pass
    return datos

# Contar ciclos
def obtener_ciclo():
    return len(leer_datos()) + 1

@app.route("/")
def index():
    datos = leer_datos()
    return render_template("index.html", datos=datos)

@app.route("/simular", methods=["POST"])
def simular():
    data = request.json
    
    produccion = float(data["produccion"])
    merma = float(data["merma"])
    transporte = float(data["transporte"])
    
    perdida = produccion * (merma + transporte)
    
    ciclo = obtener_ciclo()
    guardar_datos(ciclo, produccion, merma, transporte, perdida)
    
    return jsonify({
        "ciclo": ciclo,
        "perdida": perdida
    })

if __name__ == "__main__":
    app.run(debug=True)