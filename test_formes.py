from formes import boite, cylindre, exporter_obj


def test_boite_volume_et_sommets():
    sommets, faces, volume = boite(2, 3, 4)
    assert volume == 24
    assert len(sommets) == 8
    assert len(faces) == 6
    assert max(s[2] for s in sommets) == 4


def test_export_obj_lisible():
    sommets, faces, _ = boite(10, 10, 10)
    obj = exporter_obj(sommets, faces, "cube")
    assert obj.count("\nv ") == 8
    assert obj.count("\nf ") == 6


def test_dimensions_invalides_refusees():
    try:
        boite(0, 1, 1)
    except ValueError:
        return
    raise AssertionError("une dimension nulle a été acceptée")


def test_cylindre():
    sommets, faces, volume = cylindre(10, 20, cotes=24)
    assert len(sommets) == 48
    assert len(faces) == 26
    assert 6200 < volume < 6350
    obj = exporter_obj(sommets, faces, "pot")
    assert obj.count("\nf ") == 26
    print(f"Cylindre r=10 h=20 : volume {volume:.0f} mm3, export OBJ prêt.")


if __name__ == "__main__":
    test_boite_volume_et_sommets()
    test_export_obj_lisible()
    test_dimensions_invalides_refusees()
    test_cylindre()
    print("Tous les tests passent (4/4).")
