import csv
from pathlib import Path
from usuario import Usuario


class GestorUsuarios:
    """Administra la lista de objetos Usuario y su persistencia en CSV."""

    COLUMNAS = ["id_usuario", "nombre", "correo", "estado"]

    def __init__(self, archivo_csv: str = "usuarios.csv"):
        self.archivo_csv = Path(archivo_csv)
        self.usuarios: list[Usuario] = []
        self.cargar_csv()

    def registrar_usuario(self, usuario: Usuario) -> tuple[bool, str]:
        """Registra un objeto Usuario si el ID no está duplicado."""
        if self.buscar_por_id(usuario.id_usuario) is not None:
            return False, f"Ya existe un usuario con el ID '{usuario.id_usuario}'."
        self.usuarios.append(usuario)
        self.guardar_csv()
        return True, f"Usuario '{usuario.id_usuario}' registrado con éxito."

    def obtener_usuarios(self) -> list[Usuario]:
        """Devuelve la lista de usuarios registrados."""
        return list(self.usuarios)

    def buscar_por_id(self, id_usuario: str) -> Usuario | None:
        """Busca un usuario por su ID y retorna el objeto o None."""
        id_limpio = id_usuario.strip().upper()
        for usuario in self.usuarios:
            if usuario.id_usuario == id_limpio:
                return usuario
        return None

    def modificar_usuario(
        self,
        id_usuario: str,
        nombre: str | None = None,
        correo: str | None = None,
        estado: str | None = None,
    ) -> tuple[bool, str]:
        """Modifica datos o estado de un usuario existente."""
        usuario = self.buscar_por_id(id_usuario)
        if usuario is None:
            return False, "Usuario no encontrado."

        if estado is not None and estado.strip():
            if not usuario.cambiar_estado(estado):
                return False, "Estado inválido. Use 'activo' o 'inactivo'."

        usuario.actualizar_datos(nombre=nombre, correo=correo)
        self.guardar_csv()
        return True, f"Usuario '{usuario.id_usuario}' actualizado."

    def eliminar_usuario(self, id_usuario: str) -> tuple[bool, str]:
        """Elimina un usuario por su ID."""
        usuario = self.buscar_por_id(id_usuario)
        if usuario is None:
            return False, "Usuario no encontrado."
        self.usuarios.remove(usuario)
        self.guardar_csv()
        return True, f"Usuario '{usuario.id_usuario}' eliminado."

    def generar_resumen(self) -> dict[str, int]:
        """Calcula el total de usuarios, activos e inactivos."""
        total = len(self.usuarios)
        activos = sum(1 for u in self.usuarios if u.estado == "activo")
        inactivos = sum(1 for u in self.usuarios if u.estado == "inactivo")
        return {
            "total": total,
            "activos": activos,
            "inactivos": inactivos,
        }

    def guardar_csv(self) -> None:
        """Guarda los usuarios en el archivo CSV."""
        with self.archivo_csv.open(mode="w", newline="", encoding="utf-8") as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=self.COLUMNAS)
            escritor.writeheader()
            for usuario in self.usuarios:
                escritor.writerow(usuario.to_dict())

    def cargar_csv(self) -> None:
        """Recupera los usuarios desde el archivo CSV si existe."""
        self.usuarios = []
        if not self.archivo_csv.exists():
            return

        with self.archivo_csv.open(mode="r", newline="", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)
            for fila in lector:
                if fila.get("id_usuario") and fila.get("nombre") and fila.get("correo"):
                    self.usuarios.append(Usuario.from_dict(fila))