from flask import Blueprint, request, jsonify
import utils.db as db



user = Blueprint('user',__name__)

#crud de la tabla usuario 
@user.route('/user', methods=['POST'])
def create():
    try:
        data = request.get_json()
        # validaciones mínimas
        required = ['nombre','email','password_hash','telefono','fecha_registro','rol_id']
        for f in required:
            if f not in data:
                return jsonify({"error": f"falta campo {f}"}), 400
            
        conn = db.conexion()
        cursor = conn.cursor()
        cursor.execute("SELECT 1 FROM rol WHERE idrol = %s", (data['rol_id'],))
        if cursor.fetchone() is None:
            return jsonify({"error": "rol_id inválido"}), 400


        sql = """
        INSERT INTO usuario (nombre, email, password_hash, telefono, fecha_registro, rol_id)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        cursor.execute(sql, (
            data['nombre'],
            data['email'],
            data['password_hash'],  # en producción: hashealo
            data['telefono'],
            data['fecha_registro'],
            data['rol_id']
        ))
        conn.commit()
        new_id = cursor.lastrowid
        cursor.close()
        conn.close()
        return jsonify({"message": "usuario creado con éxito", "id_usuario": new_id}), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@user.route('/user', methods=['GET'])
def list():
    try:
        conn = db.conexion()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT 
                u.id_usuario,
                u.nombre,
                u.email,
                u.password_hash,
                u.telefono,
                u.fecha_registro,
                u.rol_id,
                r.name_rol
            FROM usuario u
            LEFT JOIN rol r ON u.rol_id = r.idrol
        """)
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify(rows), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    


@user.route('/user/<int:id>', methods=['PUT'])
def update(id):
    try:
        conn = db.conexion()
        cursor = conn.cursor()
        data = request.get_json()
        sql = "UPDATE user SET nombre = %s, email= %s, password_hash = %s, telefono = %s, fecha_registro = %s,  "
        cursor.execute(sql,(data['nombre'],
                            data['email'],
                            data['password_hash'],
                            data['telefono'],
                            data['fecha_registro'],
                            data['rol_id']
                            ))
        conn.comit()
        return{"message":"usuario actualizado correwctamente "}, 200 
    except Exception as e:
        return {"error": str(e)}, 500