import bcrypt

def generar_hash(password: str) -> str:
    """
    Genera un hash seguro para la contraseña usando bcrypt.
    Args:
        password (str): La contraseña en texto plano.
    Returns:
        str: El hash generado en formato utf-8.
    """
    password_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt(rounds=12)  # 12 es robusto, puedes aumentar si quieres más seguridad
    hashed = bcrypt.hashpw(password_bytes, salt)
    return hashed.decode('utf-8')


def verificar_password(password: str, hashed: str) -> bool:
    """
    Verifica si la contraseña coincide con el hash.
    Args:
        password (str): La contraseña en texto plano.
        hashed (str): El hash generado previamente.
    Returns:
        bool: True si la contraseña es correcta, False en caso contrario.
    """
    password_bytes = password.encode('utf-8')
    hashed_bytes = hashed.encode('utf-8')
    return bcrypt.checkpw(password_bytes, hashed_bytes)


if __name__ == "__main__":
    password = input("Introduce la contraseña a hashear: ")
    hash_generado = generar_hash(password)
    print(f"Hash generado: {hash_generado}")
    # Verificación de ejemplo
    password_verificar = input("Introduce la contraseña para verificar: ")
    if verificar_password(password_verificar, hash_generado):
        print("¡Contraseña correcta!")
    else:
        print("Contraseña incorrecta.")
