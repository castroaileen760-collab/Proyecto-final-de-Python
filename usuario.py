class Usuario:
    """Representa un usuario registrado dentro del sistema."""

    ESTADOS_VALIDOS = ("activo", "inactivo")

    def __init__(self, id_usuario: str, nombre: str, correo: str, estado: str = "activo"):
        self.id_usuario = id_usuario.strip().upper()
        self.nombre = nombre.strip()
        self.correo = correo.strip().lower()
        estado_limpio = estado.strip().lower()
        self.estado = estado_limpio if estado_limpio in self.ESTADOS_VALIDOS else "activo"

    def cambiar_estado(self, nuevo_estado: str) -> bool:
        """Cambia el estado a 'activo' o 'inactivo' si es válido."""
        estado_limpio = nuevo_estado.strip().lower()
        if estado_limpio not in self.ESTADOS_VALIDOS:
            return False
        self.estado = estado_limpio
        return True

    def actualizar_datos(self, nombre: str | None = None, correo: str | None = None) -> None:
        """Actualiza nombre y/o correo si se envían valores no vacíos."""
        if nombre is not None and nombre.strip():
            self.nombre = nombre.strip()
        if correo is not None and correo.strip():
            self.correo = correo.strip().lower()

    def to_dict(self) -> dict[str, str]:
        """Convierte el objeto Usuario en diccionario para guardar en CSV."""
        return {
            "id_usuario": self.id_usuario,
            "nombre": self.nombre,
            "correo": self.correo,
            "estado": self.estado,
        }

    @classmethod
    def from_dict(cls, datos: dict[str, str]) -> "Usuario":
        """Crea un objeto Usuario a partir de un diccionario de CSV."""
        return cls(
            id_usuario=datos.get("id_usuario", ""),
            nombre=datos.get("nombre", ""),
            correo=datos.get("correo", ""),
            estado=datos.get("estado", "activo"),
        )

    def mostrar_resumen(self) -> str:
        """Devuelve una línea legible con los datos del usuario."""
        return (
            f"ID: {self.id_usuario} | Nombre: {self.nombre} | "
            f"Correo: {self.correo} | Estado: {self.estado}"
        )