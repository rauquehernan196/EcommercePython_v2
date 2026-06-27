class ProductoNoEncontradoError(Exception):
    """Lanzada cuando un ID de producto no existe en el catálogo."""
    pass


class CantidadInvalidaError(Exception):
    """Lanzada cuando se ingresa una cantidad menor o igual a cero."""
    pass