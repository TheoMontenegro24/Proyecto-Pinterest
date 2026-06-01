from sqlmodel import SQLModel, Field


class Usuario(SQLModel, table=True):

    id: int | None = Field(default=None, primary_key=True)

    nombre: str

    username: str

    correo: str

    password: str


class UsuarioCreate(SQLModel):

    nombre: str

    username: str

    correo: str

    password: str


class Publicacion(SQLModel, table=True):

    id: int | None = Field(default=None, primary_key=True)

    titulo: str

    descripcion: str

    imagen_url: str

    fecha_publicacion: str

    usuario_id: int = Field(foreign_key="usuario.id")


class PublicacionCreate(SQLModel):

    titulo: str

    descripcion: str

    imagen_url: str

    fecha_publicacion: str

    usuario_id: int


class Comentario(SQLModel, table=True):

    id: int | None = Field(default=None, primary_key=True)

    texto: str

    usuario_id: int = Field(foreign_key="usuario.id")

    publicacion_id: int = Field(foreign_key="publicacion.id")


class ComentarioCreate(SQLModel):

    texto: str

    usuario_id: int

    publicacion_id: int