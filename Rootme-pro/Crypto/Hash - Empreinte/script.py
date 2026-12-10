import hashlib
import zipfile
from pathlib import Path

empreinte = "5bf87c113e1833abc550eac839aff565"
archive_path = Path(__file__).with_name("hidenseek.zip")
fichier_trouve = False

with zipfile.ZipFile(archive_path, "r") as archive:
    for fichier in archive.infolist():
        if fichier.is_dir():
            continue

        contenu = archive.read(fichier)
        if hashlib.md5(contenu).hexdigest() == empreinte:
            fichier_trouve = True
            print(f"Fichier correspondant : {fichier.filename}")
            print(contenu.decode("utf-8", errors="replace"))

if not fichier_trouve:
    print("Aucun fichier de l'archive ne correspond à cette empreinte.")