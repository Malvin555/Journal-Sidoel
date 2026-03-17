#!/usr/bin/env python3
"""
Generate an HTML monthly journal report from a JSON configuration file.
Output is placed in the 'generated/' folder.

Usage: python generate_journal.py <config.json>
"""

import argparse
import json
from pathlib import Path

# ----------------------------------------------------------------------
# HTML Template (identical to your design, with placeholders)
# ----------------------------------------------------------------------
HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="id">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cetak Jurnal Bulanan</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            color: #000;
            font-size: 12px;
        }

        .container {
            width: 100%;
            margin: auto;
            text-align: center;
        }

        .title {
            font-size: 16px;
            font-weight: bold;
        }

        .subtitle {
            font-size: 12px;
            margin-bottom: 20px;
        }

        /* Tabel Identitas */
        .table-identitas {
            width: 100%;
            margin-top: 10px;
            text-align: left;
        }

        .table-identitas td {
            padding: 1px;
            vertical-align: top;
        }

        /* Tabel Rekap Jurnal */
        .table-rekap {
            width: 100%;
            margin: auto;
            border-collapse: collapse;
        }

        .table-rekap,
        .table-rekap th,
        .table-rekap td {
            border: 1px solid black;
        }

        .table-rekap th,
        .table-rekap td {
            padding: 5px;
            text-align: left;
        }

        .table-rekap th {
            background-color: #ddd;
        }

        @media print {
            @page {
                size: A4;
                margin: 20mm;
            }

            button {
                display: none;
            }
        }
    </style>
</head>

<body onload="setTitleAndPrint()">

    <div class="container">
        <img src="../assets/img/header.png" alt="" width="80%">
        <div class="title" style="margin-top: 20px;">Laporan Jurnal Bulanan</div>
        <div class="subtitle">{{bulan}} {{tahun}}</div>

        <table class="table-identitas">
            <tr>
                <td><strong>Nama</strong></td>
                <td>: {{nama}}</td>
            </tr>
            <tr>
                <td><strong>Rombel</strong></td>
                <td>: {{rombel}}</td>
            </tr>
            <tr>
                <td><strong>Tempat PKL</strong></td>
                <td>: {{tempat_pkl}}</td>
            </tr>
            <tr>
                <td><strong>Pembimbing</strong></td>
                <td>: {{pembimbing}}</td>
            </tr>
        </table>

        <h3>Rekap Jurnal</h3>
        <table class="table-rekap">
            <thead>
                <tr>
                    <th>No</th>
                    <th>Tanggal</th>
                    <th>Kehadiran</th>
                    <th>Jam Masuk</th>
                    <th>Jam Pulang</th>
                    <th>Kegiatan</th>
                </tr>
            </thead>
            <tbody>
{{table_rows}}
            </tbody>
        </table>
        <h4 style="text-align: left; margin-bottom:2px">Catatan DUDI :</h4>
        <p>_______________________________________________________________________________________</p>
        <p>_______________________________________________________________________________________</p>
        <p>_______________________________________________________________________________________</p>
        <p>_______________________________________________________________________________________</p>
        <p>_______________________________________________________________________________________</p>
        <p>_______________________________________________________________________________________</p>
        <p class="mb-5">_______________________________________________________________________________________</p>

        <h4 style="text-align: left; margin-bottom:2px">Catatan Pembimbing :</h4>
        <p>_______________________________________________________________________________________</p>
        <p>_______________________________________________________________________________________</p>
        <p>_______________________________________________________________________________________</p>
        <p>_______________________________________________________________________________________</p>
        <p>_______________________________________________________________________________________</p>
        <p>_______________________________________________________________________________________</p>
        <p class="mb-5">_______________________________________________________________________________________</p>

        <table class="table-identitas">
            <tr>
                <td>
                    Instruktur DUDI,<br>
                    {{instruktur_perusahaan}}                    <br><br><br><br>
                    (________________________)
                </td>
                <td>
                    Guru Pembimbing,<br>
                    <br><br><br><br>
                    ({{pembimbing_bawah}})
                </td>
            </tr>
        </table>

        <button onclick="window.print()">Cetak Ulang</button>
    </div>

    <script>
        function setTitleAndPrint() {
            let bulan = "{{bulan}}";
            let tahun = "{{tahun}}";
            document.title = "Laporan Bulanan (" + bulan + " " + tahun + ")";
            window.print();
        }
    </script>

</body>

</html>"""


# manual No
# def generate_table_rows(entries):
#     """Generate HTML table rows from the list of journal entries."""
#     rows = []
#     for e in entries:
#         jam_pulang = e.get("jam_pulang", "")
#         row = f"""                    <tr>
#                         <td>{e["no"]}</td>
#                         <td>{e["tanggal"]}</td>
#                         <td>{e["kehadiran"]}</td>
#                         <td>{e.get("jam_masuk", "")}</td>
#                         <td>{jam_pulang}</td>
#                         <td>{e["kegiatan"]}</td>
#                     </tr>"""
#         rows.append(row)
#     return "\n".join(rows)


# ----------------------------------------------------------------------
def generate_table_rows(entries):
    """Generate HTML table rows from the list of journal entries."""
    rows = []
    for i, e in enumerate(entries, start=1):
        jam_pulang = e.get("jam_pulang", "")
        row = f"""                    <tr>
                        <td>{i}</td>
                        <td>{e["tanggal"]}</td>
                        <td>{e["kehadiran"]}</td>
                        <td>{e.get("jam_masuk", "")}</td>
                        <td>{jam_pulang}</td>
                        <td>{e["kegiatan"]}</td>
                    </tr>"""
        rows.append(row)
    return "\n".join(rows)


# ----------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(
        description="Generate monthly journal HTML from JSON config."
    )
    parser.add_argument("json_file", help="Path to the JSON configuration file.")
    args = parser.parse_args()

    json_path = Path(args.json_file)
    if not json_path.exists():
        print(f"Error: File {json_path} not found.")
        return

    # Load JSON data
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Prepare substitution dictionary
    subs = {
        "bulan": data["month"],
        "tahun": data["year"],
        "nama": data["identitas"]["nama"],
        "rombel": data["identitas"]["rombel"],
        "tempat_pkl": data["identitas"]["tempat_pkl"],
        "pembimbing": data["identitas"]["pembimbing"],
        "instruktur_perusahaan": data["instruktur_dudi"]["perusahaan"],
        "pembimbing_bawah": data["guru_pembimbing"]["nama"],
    }

    # Generate table rows
    subs["table_rows"] = generate_table_rows(data["entries"])

    # Replace placeholders in the template
    html_output = HTML_TEMPLATE
    for key, value in subs.items():
        html_output = html_output.replace(f"{{{{{key}}}}}", value)

    # Ensure output folders exist
    output_dir = Path("generated")
    output_dir.mkdir(exist_ok=True)

    assets_dir = Path("assets/img")
    assets_dir.mkdir(parents=True, exist_ok=True)

    # Write output HTML file inside generated/
    output_path = output_dir / (json_path.stem + ".html")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_output)

    print(f"Generated: {output_path}")
    print(f"Make sure to place your logo at: assets/img/header.png")


# ----------------------------------------------------------------------
if __name__ == "__main__":
    main()
