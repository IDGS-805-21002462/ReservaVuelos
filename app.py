from flask import Flask, jsonify, request
import sqlite3

app = Flask(__name__)
app.json.ensure_ascii = False
def obtener_conexion():
    conexion = sqlite3.connect('vuelos.db')
    conexion.row_factory = sqlite3.Row
    return conexion

@app.route('/api/vuelos', methods=['GET'])
def obtener_vuelos():
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM vuelos")
        vuelos = [dict(row) for row in cursor.fetchall()]
        conexion.close()
        return jsonify(vuelos), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/vuelos', methods=['POST'])
def agregar_vuelo():
    try:
        datos = request.get_json()
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute('''
            INSERT INTO vuelos (origen, destino, fecha, aerolinea, precio)
            VALUES (?, ?, ?, ?, ?)
        ''', (datos['origen'], datos['destino'], datos['fecha'], datos['aerolinea'], datos['precio']))
        conexion.commit()
        nuevo_id = cursor.lastrowid
        conexion.close()
        return jsonify({"mensaje": "Vuelo agregado exitosamente", "id": nuevo_id}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/vuelos/<int:id>', methods=['PUT'])
def modificar_vuelo(id):
    try:
        datos = request.get_json()
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute('''
            UPDATE vuelos 
            SET origen=?, destino=?, fecha=?, aerolinea=?, precio=?
            WHERE id=?
        ''', (datos['origen'], datos['destino'], datos['fecha'], datos['aerolinea'], datos['precio'], id))
        conexion.commit()
        conexion.close()
        return jsonify({"mensaje": "Vuelo actualizado exitosamente"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/vuelos/<int:id>', methods=['DELETE'])
def eliminar_vuelo(id):
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM vuelos WHERE id=?", (id,))
        conexion.commit()
        conexion.close()
        return jsonify({"mensaje": "Vuelo eliminado exitosamente"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')