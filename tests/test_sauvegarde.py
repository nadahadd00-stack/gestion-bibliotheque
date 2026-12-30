import hashlib

from bibliotheque.sauvegarde import copier, empreinte


def test_empreinte_est_un_sha256(tmp_path):
    fichier = tmp_path / "a.txt"
    fichier.write_bytes(b"bonjour")

    assert empreinte(fichier) == hashlib.sha256(b"bonjour").hexdigest()


def test_empreinte_change_avec_le_contenu(tmp_path):
    a, b = tmp_path / "a.txt", tmp_path / "b.txt"
    a.write_bytes(b"un")
    b.write_bytes(b"deux")

    assert empreinte(a) != empreinte(b)


def test_copier_conserve_le_contenu(tmp_path):
    source = tmp_path / "catalogue.json"
    source.write_text("[]", encoding="utf-8")

    copie = copier(source, tmp_path / "copie.json")

    assert copie.read_text(encoding="utf-8") == "[]"
    assert empreinte(copie) == empreinte(source)
