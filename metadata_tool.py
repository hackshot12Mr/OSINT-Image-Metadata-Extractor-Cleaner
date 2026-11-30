import os
import json
from datetime import datetime
from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS

def convert_degree(v):
    d = float(v[0])
    m = float(v[1])
    s = float(v[2])
    return d + (m / 60.0) + (s / 3600.0)

def get_gps(gi):
    try:
        l = convert_degree(gi["GPSLatitude"])
        if gi["GPSLatitudeRef"] != "N":
            l = -l
        lg = convert_degree(gi["GPSLongitude"])
        if gi["GPSLongitudeRef"] != "E":
            lg = -lg
        return f"https://www.google.com/maps?q={l},{lg}"
    except KeyError:
        return None

def savejson(imgp, rapport):
    nm = os.path.splitext(os.path.basename(imgp))[0]
    time = datetime.now().strftime("%Y%m%d_%H%M%S")
    jsonf = f"metadata_{nm}_{time}.json"
    
    with open(jsonf, "w", encoding="utf-8") as f:
        json.dump(rapport, f, indent=4, ensure_ascii=False, default=str)
    print(f"le rapport est sauvegarde dans {jsonf}")

def extract_metadata(imgp):
    try:
        img = Image.open(imgp)
        exif_data = img._getexif()
        rapport = {
            "filename": os.path.basename(imgp),
            "dimensions": f"{img.size[0]}x{img.size[1]}",
            "format": img.format,
            "scan date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "gps google maps": None,
            "exif metadata": {}
        }
        print("-" * 60)
        print(f"scan image: {rapport['filename']}")
        print(f"les dimensions: {rapport['dimensions']} | le format: {rapport['format']}")
        print("-" * 60)

        if not exif_data:
            print("aucune exif metadonnees trouvee")
            return

        gpsi = {}
        for tag, vl in exif_data.items():
            tagn = TAGS.get(tag, str(tag))
            if tagn == "GPSInfo":
                for key in vl.keys():
                    sub = GPSTAGS.get(key, str(key))
                    gpsi[sub] = vl[key]
            else:
                if isinstance(vl, bytes) and len(vl) > 50:
                    continue
                cleanvl = vl.decode(errors="ignore") if isinstance(vl, bytes) else vl
                print(f"{tagn:<25}: {cleanvl}")
                rapport["exif metadata"][tagn] = cleanvl

        if gpsi:
            mapsl = get_gps(gpsi)
            if mapsl:
                rapport["gps google maps"] = mapsl
                print("-" * 60)
                print("le lien GPS est trouve !")
                print(f"Google Maps: {mapsl}")

        print("-" * 60)
        svc = input("voulez-vous sauvegarder le rapport en json (y/n): ").strip().lower()
        if svc == "y":
            savejson(imgp, rapport)
    except Exception as e:
        print(f"erreur lors de l'extraction des metadonnees: {e}")

def clean(imgp):
    try:
        img = Image.open(imgp)
        dt = list(img.getdata())
        clean_img = Image.new(img.mode, img.size)
        clean_img.putdata(dt)
        fol, file = os.path.split(imgp)
        output = os.path.join(fol, "clean_" + file)
        clean_img.save(output)
        print("\nl'image est nettoyee avec succes !")
        print(f"le nouveau fichier est : {output}")
    except Exception as e:
        print(f"erreur lors du nettoyage de l'image: {e}")

def main():
    print("=== Metadata Extractor ===\n")
    print("1. Extract metadata")
    print("2. Clean metadata")
    choix = input("choisir une option (1 ou 2): ").strip()
    imgp = input("entrez le chemin de l'image: ").strip().strip('"')
    
    if not os.path.isfile(imgp):
        print("le chemin de l'image n'est pas valide")
        return
    
    if choix == "1":
        extract_metadata(imgp)
    elif choix == "2":
        clean(imgp)
    else:
        print("choix invalide")

if __name__ == "__main__":
    main()