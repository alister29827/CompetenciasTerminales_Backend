from passlib.context import CryptContext

# La misma configuración que en tu auth_service.py
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# La contraseña que quieres usar para tu usuario
password_to_hash = "Sandro1" 

# Generamos el hash
hashed_password = pwd_context.hash(password_to_hash)

print(f"La contraseña '{password_to_hash}' como hash es:")
print(hashed_password)