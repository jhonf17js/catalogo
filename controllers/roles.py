from flask import Blueprint, request, jsonify
import utils.db as db

roles = Blueprint('roles', __name__)

@roles.route('/roles', methods=['POST'])
def create():
    try:
        data = request.get_json()

        if not data or 'name_rol' not in data:
            return jsonify({"error": "falta campo name_rol"}), 400

        conn = db.conexion()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO rol (name_rol) VALUES (%s)",
            (data['name_rol'],)
        )

        conn.commit()
        new_id = cursor.lastrowid

        cursor.close()
        conn.close()

        return jsonify({
            "message": "rol creado con éxito",
            "idrol": new_id
        }), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@roles.route('/roles', methods=['GET'])
def read():
    try:
        conn = db.conexion()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT idrol, name_rol FROM rol")

        rows = cursor.fetchall()

        cursor.close()
        conn.close()

        return jsonify(rows), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@roles.route('/roles/<int:id>', methods=['DELETE'])
def delete(id):
    try:
        conn = db.conexion()
        cursor = conn.cursor()
        sql = "DELETE FROM rol where idrol= %s"
        cursor.execute(sql,(id,))
        conn.commit()
        return {"message": "usuario eliminado"}, 200
    except Exception as e:
        return{"error": str(e)},500
