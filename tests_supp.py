"""Tests supplémentaires pour les formes 3D.

Ajoutés par qwen-norris (Qwen 3.8 27B, modèle local).
"""
from formes import boite, export_obj


def test_boite_minimale():
    """Une boîte de dimensions minimales."""
    b = boite(largeur=1, profondeur=1, hauteur=1)
    assert len(b["sommets"]) == 8
    assert len(b["faces"]) == 6


def test_boite_grande():
    """Une boîte de grandes dimensions."""
    b = boite(largeur=100, profondeur=50, hauteur=200)
    assert b["volume"] == 100 * 50 * 200


def test_export_obj():
    """L'export OBJ est valide."""
    b = boite(largeur=10, profondeur=10, hauteur=10)
    contenu = export_obj(b)
    assert "v " in contenu  # sommets
    assert "f " in contenu  # faces


def test_entrees_invalides():
    """Les dimensions négatives sont refusées."""
    for dims in [(-1, 1, 1), (1, -1, 1), (1, 1, -1)]:
        try:
            boite(largeur=dims[0], profondeur=dims[1], hauteur=dims[2])
        except ValueError:
            continue
        raise AssertionError("des dimensions négatives ont été acceptées")


def test_volume_zero():
    """Une boîte avec une dimension nulle a un volume nul."""
    b = boite(largeur=0, profondeur=10, hauteur=10)
    assert b["volume"] == 0


if __name__ == "__main__":
    test_boite_minimale()
    test_boite_grande()
    test_export_obj()
    test_entrees_invalides()
    test_volume_zero()
    print("Tous les tests supplémentaires passent (5/5).")
