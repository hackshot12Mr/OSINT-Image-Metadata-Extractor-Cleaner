# 📸 OSINT Image Metadata Extractor & Cleaner

A Python-based **OSINT & Privacy** tool that extracts hidden **EXIF metadata** (camera model, timestamps, and GPS coordinates) from images, generates direct **Google Maps** links when GPS data is present, exports structured **JSON** reports, and strips all metadata to produce privacy-safe copies.

## ✨ Features

- **EXIF Metadata Extraction:** Reads hidden camera, device, and timestamp information from images.
- **Automatic GPS to Google Maps:** Converts raw GPS degrees/minutes/seconds into decimal coordinates and outputs a clickable Google Maps URL.
- **JSON Report Export:** Saves extracted metadata and scan details into timestamped `.json` files.
- **Metadata Cleaner (Privacy Mode):** Creates a clean copy of the image (`clean_<filename>`) stripped of all EXIF and GPS data before sharing online.

## 🛠️ Requirements

- Python 3.7+
- `Pillow`

Install dependencies:
```bash
pip install Pillow
🚀 Installation & Usage
Clone the repository:

Bash
git clone [https://github.com/](https://github.com/)<your-username>/osint-metadata-tool.git
cd osint-metadata-tool
Run the tool:

Bash
python metadata_tool.py
Choose an option:

1 — Extract metadata (with an option to save the report as .json).

2 — Clean metadata (creates a stripped copy prefixed with clean_).

📸 Example Output
Plaintext
=== Metadata Extractor ===

1. Extract metadata
2. Clean metadata
choisir une option (1 ou 2): 1
entrez le chemin de l'image: photo.jpg
------------------------------------------------------------
scan image: photo.jpg
les dimensions: 4032x3024 | le format: JPEG
------------------------------------------------------------
Make                     : Apple
Model                    : iPhone 15
DateTime                 : 2026:11:30 09:45:12
------------------------------------------------------------
le lien GPS est trouve !
Google Maps: [https://www.google.com/maps?q=36.8065,10.1815](https://www.google.com/maps?q=36.8065,10.1815)
------------------------------------------------------------
voulez-vous sauvegarder le rapport en json (y/n): y
le rapport est sauvegarde dans metadata_photo_20261130_102000.json
⚠️ Legal Disclaimer
This tool is intended for educational purposes, personal privacy protection, and authorized OSINT research only. Always respect privacy laws and obtain permission before analyzing third-party data.

📄 License
This project is open-source under the MIT License.
