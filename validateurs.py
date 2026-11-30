
import functools

def valider_positif(*indices: int):
    """Décorateur qui valide les arguments aux indices donnés."""

    def decorator(func):

        @functools.wraps(func)
        def wrapper(*args, **kwargs):

            for idx in indices:
                if idx < len(args):
                    value = args[idx]

                    if not isinstance(value, (int, float)) or value <= 0:
                        raise ValueError(
                            f"L'argument à l'index {idx} doit être un nombre positif."
                        )

            return func(*args, **kwargs)

        return wrapper

    return decorator


class Rectangle:
    def __init__(self, largeur: float, hauteur: float):
        self.largeur = largeur
        self.hauteur = hauteur

        if largeur <= 0 or hauteur <= 0:
            raise ValueError("La largeur et la hauteur doivent être positives.")

    @valider_positif(1)  # Valide le facteur
    def aire(self, facteur: float = 1.0) -> float:
        return self.largeur * self.hauteur * facteur


# Création d'un rectangle
r = Rectangle(5, 4)

# Calcul de l'aire
print(r.aire())       # 20
print(r.aire(2))      # 40

# Test avec un facteur négatif
print(r.aire(-2))     # ValueError
