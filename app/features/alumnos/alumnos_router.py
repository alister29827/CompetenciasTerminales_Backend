from fastapi import APIRouter

# Creamos un router específico para los alumnos
alumnos_router = APIRouter()

@alumnos_router.get("/")
def read_alumnos_root():
    """
    Este endpoint de ejemplo devuelve un simple saludo.
    """
    return {"message": "Hola Tania, desde aqui desde la oficina AJ"}
