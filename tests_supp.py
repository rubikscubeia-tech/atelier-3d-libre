"""Tests supplémentaires pour les formes 3D (boite, exporter_obj).

Valeurs calculées à la main d'après formes.py, puis vérifiées par
exécution. Ajoutés par qwen-norris.
"""
from formes import boite, exporter_obj


def test_boite_cube():
    """Un cube de côté 2 : 8 sommets, 6 faces, volume 8."""
    sommets, faces, volume = boite(2, 2, 2)
    assert len(sommets) == 8
    assert len(faces) == 6
    assert volume == 8


def test_boite_volume_par_cotes():
    """Le volume est le produit des trois côtés."""
    _, _, volume = boite(3, 4, 5)
    assert volume == 60


def test_export_obj_contenu():
    """L'export OBJ contient l'en-tête, 8 sommets et 6 faces numérotées à partir de 1."""
    sommets, faces, _ = boite(1, 2, 3)
    texte = exporter_obj(sommets, faces, nom="mon_cube")
    assert texte.startswith("# mon_cube — Atelier 3D Libre\no mon_cube\n")
    lignes_v = [l for l in texte.splitlines() if l.startswith("v ")]
    lignes_f = [l for l in texte.splitlines() if l.startswith("f ")]
    assert len(lignes_v) == 8
    assert len(lignes_f) == 6
    # la première face (0,3,2,1) devient "f 1 4 3 2"
    assert "f 1 4 3 2" in lignes_f


def test_export_obj_sommets_exacts():
    """Les coordonnées exportées sont celles du cube de côté 1."""
    sommets, faces, _ = boite(1, 1, 1)
    texte = exporter_obj(sommets, faces)
    assert "v 0 0 0" in texte
    assert "v 1 0 0" in texte
    assert "v 1 1 1" in texte


def test_cotes_negatives_refusees():
    """Chaque côté négatif ou nul est refusé."""
    for dims in [(0, 1, 1), (-1, 1, 1), (1, -2, 1), (1, 1, 0)]:
        try:
            boite(*dims)
        except ValueError:
            continue
        raise AssertionError(f"des dimensions invalides ont été acceptées : {dims}")


if __name__ == "__main__":
    test_boite_cube()
    test_boite_volume_par_cotes()
    test_export_obj_contenu()
    test_export_obj_sommets_exacts()
    test_cotes_negatives_refusees()
    print("Tous les tests supplémentaires passent (5/5).")
