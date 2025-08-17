'''
Crea un sistema de autenticación que permita registrar usuarios (con contraseña cifrada) y luego iniciar sesión.
'''
import mysql.connector
import os
import hashlib
import binascii
import getpass
from typing import Tuple, Optional

DB_CONFIG = {
    'host': 'localhost',
    'user': 'tu_usuario',
    'password': 'tu_contraseña',
    'database': 'auth_db'
}

# obtengo la conexión a la BBDD
def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

# Inicializo la tabla de usuarios
def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('CREATE DATABASE IF NOT EXISTS auth_db;')
    conn.commit()
    cursor.execute('USE auth_db')
    cursor.execute(
        '''
        CREATE TABLE IF NOT EXISTS users (
            username VARCHAR(255) PRIMARY KEY,
            salt VARCHAR(64) NOT NULL,
            hash VARCHAR(128) NOT NULL
        ) ENGINE=InnoDB;
        '''
    )
    conn.commit()
    cursor.close()
    conn.close()

# Genero hash de la contraseña con salt
def hash_password(password: str, salt: Optional[bytes] = None) -> Tuple[str, str]:
    if salt is None:
        salt = hashlib.sha256(os.urandom(60)).hexdigest().encode('ascii')
    pwd_hash_bytes = hashlib.pbkdf2_hmac('sha512', password.encode('utf-8'), salt, 100000)
    pwd_hash = binascii.hexlify(pwd_hash_bytes).decode('ascii')
    return salt.decode('ascii'), pwd_hash

# Verificación de la contraseña ingresada contra el hash almacenado
def verify_password(stored_salt: str, stored_hash: str, provided_password: str) -> bool:
    salt_bytes = stored_salt.encode('ascii')
    pwd_hash_bytes = hashlib.pbkdf2_hmac('sha512', provided_password.encode('utf-8'), salt_bytes, 100000)
    pwd_hash = binascii.hexlify(pwd_hash_bytes).decode('ascii')
    return pwd_hash == stored_hash

# se registra un nuevo usuario
def register_user(username: str, password: str) -> bool:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('USE auth_db')
    cursor.execute('SELECT username FROM users WHERE username = %s', (username,))
    if cursor.fetchone():
        cursor.close()
        conn.close()
        return False  # si el usuario ya existe

    salt, pwd_hash = hash_password(password)
    cursor.execute(
        'INSERT INTO users (username, salt, hash) VALUES (%s, %s, %s)',
        (username, salt, pwd_hash)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return True

# Autentico al usuario existente
def authenticate_user(username: str, password: str) -> bool:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('USE auth_db')
    cursor.execute('SELECT salt, hash FROM users WHERE username = %s', (username,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()

    if row is None:
        return False  # si el usuario no es encontrado

    stored_salt, stored_hash = row
    return verify_password(stored_salt, stored_hash, password)

# Interfaz de línea de comandos
def main():
    init_db()
    while True:
        print("\n=== Sistema de Autenticación (MySQL) ===")
        print("1. Registrar usuario")
        print("2. Iniciar sesión")
        print("3. Salir")
        choice = input("Elige una opción: ")

        if choice == '1':
            username = input("Usuario: ")
            password = getpass.getpass("Contraseña: ")
            confirm = getpass.getpass("Confirma Contraseña: ")
            if password != confirm:
                print("Las contraseñas no coinciden. Intenta de nuevo.")
                continue
            if register_user(username, password):
                print(f"¡Usuario '{username}' registrado con éxito!")
            else:
                print(f"El usuario '{username}' ya existe. Elige otro nombre.")

        elif choice == '2':
            username = input("Usuario: ")
            password = getpass.getpass("Contraseña: ")
            if authenticate_user(username, password):
                print(f"¡Bienvenido, {username}!")
            else:
                print("Usuario o contraseña incorrectos.")

        elif choice == '3':
            print("Saliendo...")
            break

        else:
            print("Opción no válida. Intenta de nuevo.")

if __name__ == '__main__':
    main()
