"""Formes 3D paramétriques simples et export OBJ, sans bibliothèque externe."""


def boite(largeur, profondeur, hauteur):
    """Renvoie (sommets, faces, volume) d'une boîte posée sur le sol."""
    for nom, v in [("largeur", largeur), ("profondeur", profondeur),
                   ("hauteur", hauteur)]:
        if v <= 0:
            raise ValueError(f"{nom} doit être positif")
    x, y, z = largeur, profondeur, hauteur
    sommets = [(0, 0, 0), (x, 0, 0), (x, y, 0), (0, y, 0),
               (0, 0, z), (x, 0, z), (x, y, z), (0, y, z)]
    faces = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4),
             (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    return sommets, faces, largeur * profondeur * hauteur


def exporter_obj(sommets, faces, nom="objet"):
    lignes = [f"# {nom} — Atelier 3D Libre", f"o {nom}"]
    lignes += [f"v {x} {y} {z}" for x, y, z in sommets]
    lignes += ["f " + " ".join(str(i + 1) for i in face) for face in faces]
    return "\n".join(lignes) + "\n"


import math


def cylindre(rayon, hauteur, cotes=24):
    """Cylindre approché par un prisme : (sommets, faces, volume approché)."""
    if rayon <= 0 or hauteur <= 0:
        raise ValueError("rayon et hauteur doivent être positifs")
    if cotes < 3:
        raise ValueError("il faut au moins 3 côtés")
    sommets = []
    for z in (0, hauteur):
        for i in range(cotes):
            a = 2 * math.pi * i / cotes
            sommets.append((round(rayon * math.cos(a), 6),
                            round(rayon * math.sin(a), 6), z))
    faces = []
    for i in range(cotes):
        j = (i + 1) % cotes
        faces.append((i, j, cotes + j, cotes + i))
    faces.append(tuple(range(cotes - 1, -1, -1)))
    faces.append(tuple(range(cotes, 2 * cotes)))
    volume = math.pi * rayon ** 2 * hauteur
    return sommets, faces, volume
