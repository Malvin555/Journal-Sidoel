# Journal-Sidoel: Monthly Journal Report Generator

A Python tool designed for **SMK TRIATMA JAYA SCHOOL** to automate the generation of monthly journal reports (PDF/HTML) from JSON data.

## 🚀 Features
- Generates professional HTML reports ready for printing.
- Specifically formatted for SMK PKL (Praktek Kerja Lapangan) journals.
- Supports monthly recaps with identity management.
- Dynamic placeholders for students, mentors, and industry supervisors.

## 📁 Project Structure
- `main.py`: The core script that generates the HTML report.
- `data/`: Contains JSON configuration files for each month.
  - `template.json`: A reference for creating new monthly data.
- `assets/img/`: Store images like `header.png` for report headers.
- `generated/`: Output directory where HTML reports are saved.

## 🛠️ Setup
1. **Clone the repository** (if applicable).
2. **Prerequisites**: Python 3.6+ installed.
3. **No External Dependencies**: This project uses standard Python libraries.

## ⚙️ Usage
Run the script by providing the path to a JSON configuration file:

```bash
python main.py data/january-2026.json
```

The output will be generated in the `generated/` folder. Open the resulting `.html` file in your browser to view or print (Chrome/Edge recommended for "Save as PDF").

## 📄 Data Format (JSON)
Each month requires a JSON file in the `data/` folder. Refer to `data/template.json` for the required structure:
- `month`, `year`: The time period.
- `identitas`: Student name, class (rombel), and PKL location.
- `entries`: Daily activity logs.
- `instruktur_dudi`: Industry supervisor information.
- `guru_pembimbing`: School mentor information.

---
*Created for SMK TRIATMA JAYA SCHOOL PKL Journals.*
