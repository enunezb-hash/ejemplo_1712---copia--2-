from typing import Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Mi primera API",
    description="API sencilla de gestión de usuarios",
    version="1.0.0"
)


# Modelos de datos
class Usuario(BaseModel):
    nombre: str
    correo: str
    edad: int


class UsuarioRead(Usuario):
    id: int


class UsuarioUpdate(BaseModel):
    nombre: Optional[str] = None
    correo: Optional[str] = None
    edad: Optional[int] = None


# Base de datos temporal
usuarios = []
contador = 1


# Endpoint principal
@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido a mi API FastAPI"}


# Registrar usuario
@app.post("/usuarios", response_model=UsuarioRead)
def crear_usuario(usuario: Usuario):
    global contador

    nuevo_usuario = {
        "id": contador,
        "nombre": usuario.nombre,
        "correo": usuario.correo,
        "edad": usuario.edad
    }

    usuarios.append(nuevo_usuario)
    contador += 1

    return nuevo_usuario


# Listar usuarios
@app.get("/usuarios", response_model=list[UsuarioRead])
def listar_usuarios():
    return usuarios


# Buscar usuario por ID
@app.get("/usuarios/{id}", response_model=UsuarioRead)
def buscar_usuario(id: int):
    for usuario in usuarios:
        if usuario["id"] == id:
            return usuario

    raise HTTPException(
        status_code=404,
        detail="Usuario no encontrado"
    )


# Actualizar usuario completo (PUT)
@app.put("/usuarios/{id}", response_model=UsuarioRead)
def actualizar_usuario(id: int, datos: Usuario):
    for usuario in usuarios:
        if usuario["id"] == id:
            usuario.update(datos.model_dump())
            return usuario

    raise HTTPException(
        status_code=404,
        detail="Usuario no encontrado"
    )


# Actualizar usuario parcialmente (PATCH)
@app.patch("/usuarios/{id}", response_model=UsuarioRead)
def actualizar_usuario_parcial(id: int, datos: UsuarioUpdate):
    for usuario in usuarios:
        if usuario["id"] == id:
            datos_actualizados = datos.model_dump(exclude_unset=True)
            usuario.update(datos_actualizados)
            return usuario

    raise HTTPException(
        status_code=404,
        detail="Usuario no encontrado"
    )


# Eliminar usuario
@app.delete("/usuarios/{id}")
def eliminar_usuario(id: int):
    for usuario in usuarios:
        if usuario["id"] == id:
            usuarios.remove(usuario)
            return {"mensaje": "Usuario eliminado correctamente"}

    raise HTTPException(
        status_code=404,
        detail="Usuario no encontrado"
    )
    
# Trabajo cooperativo
# hello
#Ola bola
#se logro muchachos se pudoooooooooooo
#127
#<<<<<<< HEAD
#

#=======
#Que fueeee
#>>>>>>> 058417c3ba27bbf40ec7e1fa8858c9ff9c424b04
# se pudo?
#creo que si