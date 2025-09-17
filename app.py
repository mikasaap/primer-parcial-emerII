from flask import Flask , jsonify, request

app = Flask(__name__)

estudiantes = [
        {"id": 1, "nombre": "Ana Flores", "carrera": "Auditoria"},
        {"id": 2, "nombre": "Luis Loza", "carrera": "Sistemas"},
        {"id": 3, "nombre": "Marta Pinto", "carrera": "Derecho"}
    ]

@app.route('/')
def home():
    return "<h1>Bienvenido al sistema de estudiantes</h1>"

@app.route('/curso')
def curso():
    return jsonify({
        "curso": "Gestion de Estudiantes",
        "semestre": "II-2025",
        "estudiantes": "Miguel David"}), 200

@app.route('/estudiantes', methods=['GET'])
def ver_estudiantes():
    return jsonify(estudiantes), 200

@app.route('/estudiantes/<int:id>', methods=['GET'])
def ver_estudiante_por_id(id):
    estudiante = None
    for e in estudiantes:
        if e['id'] == id:
            estudiante = e
            break
    if estudiante:
        return jsonify(estudiante), 200
    return jsonify({'error': 'Estudiante no encontrado'}), 404

@app.route('/estudiantes', methods=['POST'])
def agregar_estudiante():   
    nuevo_estudiante = {
        'id': len(estudiantes) + 1,
        'nombre': request.json.get('nombre', ''),
        'carrera': request.json.get('carrera', '')
    }
    estudiantes.append(nuevo_estudiante)
    return jsonify({'mensaje': 'Estudiante agregado correctamente'}), 201

@app.route('/estudiantes/<int:id>', methods=['DELETE'])
def eliminar_estudiante(id):
    global estudiantes
    estudiante_existente = next((e for e in estudiantes if e['id'] == id), None)

    if estudiante_existente is None:
        return jsonify({'error': 'Estudiante no encontrado'}), 404

    estudiantes = [e for e in estudiantes if e['id'] != id]
    return jsonify({'mensaje': 'Estudiante eliminado correctamente'}), 200
  

if __name__ == '__main__':
    app.run(debug=True)


