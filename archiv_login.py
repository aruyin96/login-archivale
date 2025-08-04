import bcrypt
import pymysql
import socket

# Conexión a MariaDB
db = pymysql.connect(
    host="localhost",
    user="tu_usuario_mariadb",
    password="tu_contraseña_mariadb",
    database="tablas_archiv"
)
cursor = db.cursor()

# Obtener IP local como ejemplo
def obtener_ip():
    return socket.gethostbyname(socket.gethostname())

# Registrar usuario con contraseña hasheada
def registrar_usuario(username, password):
    password_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    try:
        cursor.execute("INSERT INTO usuarios (username, password_hash) VALUES (%s, %s)", 
                       (username, password_hash.decode()))
        db.commit()
        print("✅ Usuario registrado correctamente.")
    except pymysql.err.IntegrityError:
        print("❌ El usuario ya existe.")

# Login y logueo del intento
def login(username, password):
    cursor.execute("SELECT password_hash FROM usuarios WHERE username = %s", (username,))
    resultado = cursor.fetchone()

    exito = False
    if resultado:
        stored_hash = resultado[0].encode()
        if bcrypt.checkpw(password.encode(), stored_hash):
            print("✅ Login exitoso")
            exito = True
        else:
            print("❌ Contraseña incorrecta")
    else:
        print("❌ Usuario no encontrado")

    ip = obtener_ip()
    cursor.execute("INSERT INTO login_logs (username, exito, ip_origen) VALUES (%s, %s, %s)", 
                   (username, exito, ip))
    db.commit()

# Ejemplo de uso
if __name__ == "__main__":
    # registrar_usuario("usuario1", "claveSegura123")  # Descomentar para registrar
    login("usuario1", "claveSegura123")               # Ejecutar login
