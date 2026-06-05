#!/usr/bin/env python3
"""Generate a weekly MES/Qlik production-control report from the exported XLSX.

The script intentionally uses only the Python standard library so it can run in
minimal environments without pandas/openpyxl.
"""

from __future__ import annotations

import argparse
import csv
import re
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

XLSX_NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def col_to_idx(cell_ref: str) -> int:
    match = re.match(r"([A-Z]+)", cell_ref)
    if not match:
        raise ValueError(f"Invalid cell reference: {cell_ref}")
    idx = 0
    for char in match.group(1):
        idx = idx * 26 + ord(char) - 64
    return idx - 1


def excel_serial_to_date(value: float | int | str) -> str:
    return (datetime(1899, 12, 30) + timedelta(days=float(value))).date().isoformat()


def excel_serial_to_time(value: float | int | str) -> str:
    return (datetime(1899, 12, 30) + timedelta(days=float(value))).strftime("%H:%M:%S")


def read_shared_strings(zf: ZipFile) -> list[str]:
    root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
    values: list[str] = []
    for item in root.findall(XLSX_NS + "si"):
        values.append("".join(text_node.text or "" for text_node in item.iter(XLSX_NS + "t")))
    return values


def read_first_sheet_rows(xlsx_path: Path) -> tuple[str, list[list[object | None]]]:
    with ZipFile(xlsx_path) as zf:
        workbook = ET.fromstring(zf.read("xl/workbook.xml"))
        sheet_name = workbook.find(XLSX_NS + "sheets").find(XLSX_NS + "sheet").attrib["name"]
        shared_strings = read_shared_strings(zf)
        worksheet = ET.fromstring(zf.read("xl/worksheets/sheet1.xml"))

        rows: list[list[object | None]] = []
        for row in worksheet.find(XLSX_NS + "sheetData").findall(XLSX_NS + "row"):
            cells: list[object | None] = []
            for cell in row.findall(XLSX_NS + "c"):
                idx = col_to_idx(cell.attrib["r"])
                while len(cells) <= idx:
                    cells.append(None)

                value_node = cell.find(XLSX_NS + "v")
                value: object | None = None if value_node is None else value_node.text
                if cell.attrib.get("t") == "s" and value is not None:
                    value = shared_strings[int(value)]
                elif value is not None:
                    try:
                        numeric_value = float(value)
                        value = int(numeric_value) if numeric_value.is_integer() else numeric_value
                    except ValueError:
                        pass
                cells[idx] = value
            rows.append(cells)
    return sheet_name, rows


def normalized_records(xlsx_path: Path) -> tuple[str, list[str], list[dict[str, object | None]]]:
    sheet_name, rows = read_first_sheet_rows(xlsx_path)
    headers = [str(header) for header in rows[0]]
    records: list[dict[str, object | None]] = []

    for row in rows[1:]:
        record = {headers[i]: row[i] if i < len(row) else None for i in range(len(headers))}
        if record.get("Data controllo") is not None:
            record["Data controllo"] = excel_serial_to_date(record["Data controllo"])
        if record.get("Ora Controllo") is not None:
            record["Ora Controllo"] = excel_serial_to_time(record["Ora Controllo"])
        records.append(record)
    return sheet_name, headers, records


def build_aggregates(records: list[dict[str, object | None]]) -> dict[str, dict[str, object]]:
    aggregates: dict[str, dict[str, object]] = {}
    for machine in sorted({str(record["Macchina"]) for record in records}):
        machine_rows = [record for record in records if record["Macchina"] == machine]
        controls = {record["ID Controllo"] for record in machine_rows}
        nc_controls = {record["ID Controllo"] for record in machine_rows if record["Esito controllo"] == "Non conforme"}
        nc_measurements = [record for record in machine_rows if record["Esito misurazione"] == "Non conforme"]
        articles = Counter(str(record["Articolo"]) for record in machine_rows)
        controls_by_date: defaultdict[str, set[object | None]] = defaultdict(set)
        nc_controls_by_date: defaultdict[str, set[object | None]] = defaultdict(set)
        for record in machine_rows:
            date = str(record["Data controllo"])
            controls_by_date[date].add(record["ID Controllo"])
            if record["Esito controllo"] == "Non conforme":
                nc_controls_by_date[date].add(record["ID Controllo"])

        nc_details = Counter(
            (str(record["Articolo"]), str(record["Caratteristica"])) for record in nc_measurements
        )
        aggregates[machine] = {
            "rows": len(machine_rows),
            "controls": len(controls),
            "nc_controls": len(nc_controls),
            "mis_nc": len(nc_measurements),
            "articles": len(articles),
            "top_articles": articles.most_common(),
            "controls_by_date": {date: len(ids) for date, ids in sorted(controls_by_date.items())},
            "nc_controls_by_date": {date: len(ids) for date, ids in sorted(nc_controls_by_date.items())},
            "nc_details": nc_details.most_common(),
        }
    return aggregates


def write_csv_outputs(output_dir: Path, headers: list[str], records: list[dict[str, object | None]], aggregates: dict[str, dict[str, object]]) -> None:
    with (output_dir / "controlli_settimana_22_2026_normalizzati.csv").open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=headers)
        writer.writeheader()
        writer.writerows(records)

    summary_fields = [
        "Macchina",
        "Righe misurazione",
        "Controlli distinti",
        "Controlli conformi",
        "Controlli non conformi",
        "% controlli NC",
        "Misurazioni non conformi",
        "Articoli distinti",
    ]
    with (output_dir / "riepilogo_macchine_settimana_22_2026.csv").open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=summary_fields)
        writer.writeheader()
        for machine, aggregate in aggregates.items():
            controls = int(aggregate["controls"])
            nc_controls = int(aggregate["nc_controls"])
            writer.writerow(
                {
                    "Macchina": machine,
                    "Righe misurazione": aggregate["rows"],
                    "Controlli distinti": controls,
                    "Controlli conformi": controls - nc_controls,
                    "Controlli non conformi": nc_controls,
                    "% controlli NC": f"{(nc_controls / controls * 100) if controls else 0:.1f}%",
                    "Misurazioni non conformi": aggregate["mis_nc"],
                    "Articoli distinti": aggregate["articles"],
                }
            )


def controls_with_inconsistent_outcome(records: list[dict[str, object | None]]) -> list[tuple[object | None, str, str, int, int]]:
    grouped: defaultdict[object | None, list[dict[str, object | None]]] = defaultdict(list)
    for record in records:
        grouped[record["ID Controllo"]].append(record)

    inconsistent: list[tuple[object | None, str, str, int, int]] = []
    for control_id, rows in grouped.items():
        control_outcomes = {row["Esito controllo"] for row in rows}
        if control_outcomes == {"Conforme"} and any(row["Esito misurazione"] == "Non conforme" for row in rows):
            inconsistent.append(
                (
                    control_id,
                    str(rows[0]["Macchina"]),
                    str(rows[0]["Articolo"]),
                    sum(row["Esito misurazione"] == "Non conforme" for row in rows),
                    len(rows),
                )
            )
    return inconsistent


def write_markdown_report(
    output_dir: Path,
    source_name: str,
    sheet_name: str,
    records: list[dict[str, object | None]],
    aggregates: dict[str, dict[str, object]],
) -> None:
    dates = sorted({str(record["Data controllo"]) for record in records})
    total_controls = len({record["ID Controllo"] for record in records})
    total_nc_controls = len({record["ID Controllo"] for record in records if record["Esito controllo"] == "Non conforme"})
    total_nc_measurements = sum(record["Esito misurazione"] == "Non conforme" for record in records)
    inconsistent_controls = controls_with_inconsistent_outcome(records)

    markdown: list[str] = []
    markdown.append("# Report settimanale controlli in produzione - Settimana 22/2026\n")
    markdown.append(f"Fonte dati: esportazione Qlik/MES `{source_name}`, foglio `{sheet_name}`.\n")
    markdown.append(
        f"Periodo rilevato nel file: **{dates[0]} - {dates[-1]}**. "
        "La settimana ISO 22/2026 va da lunedì 2026-05-25 a domenica 2026-05-31.\n"
    )
    markdown.append("\n## Sintesi generale\n")
    markdown.append(f"- Righe di misurazione analizzate: **{len(records)}**.\n")
    markdown.append(f"- Controlli distinti: **{total_controls}**.\n")
    markdown.append(
        f"- Controlli con esito non conforme: **{total_nc_controls}** "
        f"(**{total_nc_controls / total_controls * 100:.1f}%** dei controlli).\n"
    )
    markdown.append(f"- Misurazioni non conformi: **{total_nc_measurements}**.\n")
    markdown.append(f"- Macchine presenti: **{len(aggregates)}**.\n")

    if inconsistent_controls:
        markdown.append("\n## Attenzioni sulla coerenza degli esiti\n")
        markdown.append(
            "Sono presenti controlli con `Esito controllo = Conforme` ma con una o più righe "
            "di `Esito misurazione = Non conforme`; questi casi sono riportati come conformi nel "
            "conteggio dei controlli, ma le relative misurazioni NC restano evidenziate.\n"
        )
        markdown.append("\n| ID Controllo | Macchina | Articolo | Misurazioni NC | Righe totali controllo |\n")
        markdown.append("|---:|---|---|---:|---:|\n")
        for control_id, machine, article, nc_count, total_rows in inconsistent_controls:
            markdown.append(f"| {control_id} | {machine} | {article} | {nc_count} | {total_rows} |\n")

    markdown.append("\n## Riepilogo per macchina\n")
    markdown.append(
        "| Macchina | Righe misurazione | Controlli distinti | Controlli conformi | "
        "Controlli non conformi | % controlli NC | Misurazioni NC | Articoli distinti |\n"
    )
    markdown.append("|---|---:|---:|---:|---:|---:|---:|---:|\n")
    for machine, aggregate in aggregates.items():
        controls = int(aggregate["controls"])
        nc_controls = int(aggregate["nc_controls"])
        markdown.append(
            f"| {machine} | {aggregate['rows']} | {controls} | {controls - nc_controls} | "
            f"{nc_controls} | {(nc_controls / controls * 100) if controls else 0:.1f}% | "
            f"{aggregate['mis_nc']} | {aggregate['articles']} |\n"
        )

    markdown.append("\n## Dettaglio per macchina\n")
    for machine, aggregate in aggregates.items():
        controls = int(aggregate["controls"])
        nc_controls = int(aggregate["nc_controls"])
        markdown.append(f"\n### {machine}\n")
        markdown.append(
            f"- Controlli distinti: **{controls}**; non conformi: **{nc_controls}** "
            f"(**{(nc_controls / controls * 100) if controls else 0:.1f}%**).\n"
        )
        markdown.append(
            f"- Righe di misurazione: **{aggregate['rows']}**; "
            f"misurazioni non conformi: **{aggregate['mis_nc']}**.\n"
        )
        markdown.append(f"- Articoli distinti controllati: **{aggregate['articles']}**.\n")
        markdown.append(
            "- Controlli per giorno: "
            + ", ".join(f"{date}: {count}" for date, count in aggregate["controls_by_date"].items())
            + ".\n"
        )
        nc_by_date = {date: count for date, count in aggregate["nc_controls_by_date"].items() if count}
        if nc_by_date:
            markdown.append(
                "- Controlli non conformi per giorno: "
                + ", ".join(f"{date}: {count}" for date, count in nc_by_date.items())
                + ".\n"
            )
        else:
            markdown.append("- Controlli non conformi per giorno: nessuno.\n")
        markdown.append(
            "- Articoli più presenti: "
            + ", ".join(f"{article} ({count} righe)" for article, count in aggregate["top_articles"][:5])
            + ".\n"
        )
        if aggregate["nc_details"]:
            markdown.append("- Principali misurazioni non conformi per articolo/caratteristica:\n")
            for (article, characteristic), count in aggregate["nc_details"][:10]:
                markdown.append(f"  - {article} — {characteristic}: {count} misurazioni NC.\n")
        else:
            markdown.append("- Misurazioni non conformi: nessuna.\n")

    markdown.append("\n## Note metodologiche\n")
    markdown.append(
        "- Le righe del file rappresentano misurazioni/dettagli; i conteggi dei controlli sono stati "
        "deduplicati tramite `ID Controllo`.\n"
    )
    markdown.append(
        "- Un controllo è conteggiato come non conforme se almeno una riga associata ha "
        "`Esito controllo = Non conforme`.\n"
    )
    markdown.append(
        "- Il file normalizzato e il riepilogo tabellare sono disponibili rispettivamente in "
        "`reports/controlli_settimana_22_2026_normalizzati.csv` e "
        "`reports/riepilogo_macchine_settimana_22_2026.csv`.\n"
    )
    (output_dir / "report_settimanale_macchine_settimana_22_2026.md").write_text("".join(markdown), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate MES weekly machine report from XLSX export")
    parser.add_argument("xlsx", type=Path, help="Path to the Qlik/MES XLSX export")
    parser.add_argument("--output-dir", type=Path, default=Path("reports"), help="Directory for generated report files")
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    sheet_name, headers, records = normalized_records(args.xlsx)
    aggregates = build_aggregates(records)
    write_csv_outputs(args.output_dir, headers, records, aggregates)
    write_markdown_report(args.output_dir, args.xlsx.name, sheet_name, records, aggregates)


if __name__ == "__main__":
    main()
