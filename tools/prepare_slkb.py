"""Rebuild the ten registered development labs from the SLKB count dump."""

import argparse
from contextlib import closing
from hashlib import md5
from io import TextIOWrapper
from pathlib import Path, PurePosixPath
import re
import sqlite3
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import pandas as pd

if __package__:
    from .prepare_count_screens import normalize_unit, write_candidates
else:
    from prepare_count_screens import normalize_unit, write_candidates


STUDIES = {
    "26864203": "WONG16", "28319113": "SHEN17", "29251726": "NAJM18", "29452643": "ZHAO18",
    "30033366": "HORLBECK18", "33637726": "THOMPSON21", "33956155": "DIEHL21",
    "34469736": "PARRISH21", "34857952": "ITO21", "36060092": "TANG22",
}
ARCHIVE_MD5 = "7086d54b802d3a331381c80a524fb29f"
TABLES = {"cdko_experiment_design", "cdko_sgrna_counts"}
TABLE_STATEMENT = re.compile(r'\s*(?:CREATE TABLE(?: IF NOT EXISTS)?|INSERT INTO)\s+["`\[]?(\w+)', re.I)


def import_count_tables(archive, database):
    """Stream the two required tables from the pinned deposit into SQLite."""
    with ZipFile(archive) as bundle:
        files = [name for name in bundle.namelist() if PurePosixPath(name).name == "SLKB-sqlite3_dump.sql"]
        if len(files) != 1:
            raise ValueError("Expected one SLKB-sqlite3_dump.sql in the archive")
        with TextIOWrapper(bundle.open(files[0]), encoding="utf-8-sig") as stream, database:
            pending = []
            for line in stream:
                if not pending:
                    match = TABLE_STATEMENT.match(line)
                    if not match or match[1].lower() not in TABLES:
                        continue
                pending.append(line)
                if line.rstrip().endswith(";"):
                    statement = "".join(pending)
                    if sqlite3.complete_statement(statement):
                        database.execute(statement)
                        pending.clear()
            if pending:
                raise ValueError("Incomplete SQL statement in the SLKB dump")
    actual = {name for (name,) in database.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
    if actual != TABLES:
        raise ValueError("SLKB dump did not provide both required count and design tables")


def rebuild(database, studies):
    with closing(database.execute(
        "SELECT DISTINCT study_origin, cell_line_origin FROM cdko_sgrna_counts ORDER BY 1, 2"
    )) as cursor:
        cells = cursor.fetchall()
    for paper, cell in cells:
        lab = studies.get(str(paper))
        if lab is None:
            continue
        if cell is None:
            raise ValueError(f"Missing cell-line identifier for {lab}")
        block = pd.read_sql_query(
            """SELECT a.sgRNA_target_name AS a, b.sgRNA_target_name AS b,
                      c.target_type AS kind, c.T0_counts AS initial, c.TEnd_counts AS final
               FROM cdko_sgrna_counts c
               LEFT JOIN cdko_experiment_design a ON c.guide_1_id = a.sgRNA_id
               LEFT JOIN cdko_experiment_design b ON c.guide_2_id = b.sgRNA_id
               WHERE c.study_origin = ? AND c.cell_line_origin = ?""",
            database, params=(paper, cell),
        )
        if block[["a", "b", "kind"]].isna().any().any():
            raise ValueError(f"Missing guide or construct annotation for {lab}/{cell}")
        initial, final = (
            block[column].astype("string").str.split(";", expand=True)
            .replace(r"(?i)^\s*(?:nan|na)?\s*$", pd.NA, regex=True)
            .astype(float).dropna(axis=1, how="all")
            for column in ("initial", "final")
        )
        complete = initial.notna().all(axis=1) & final.notna().all(axis=1)
        if initial.empty or final.empty:
            raise ValueError(f"Incomplete active replicate counts for {lab}/{cell}")
        dropped = {}
        if not complete.all():
            if (lab, cell) != ("WONG16", "OVCAR8"):
                raise ValueError(f"Incomplete active replicate counts for {lab}/{cell}")
            dropped = block.loc[~complete, "kind"].value_counts().to_dict()
            block, initial, final = (frame.loc[complete].reset_index(drop=True) for frame in (block, initial, final))
        a, b = block.a, block.b
        controls = block.kind.eq("Control")
        singles = block.kind.eq("Single")
        doubles = block.kind.eq("Dual") & a.ne(b) & a.ne("CONTROL") & b.ne("CONTROL")
        pairs, receipt = normalize_unit(initial, final, a.mask(singles & a.eq("CONTROL"), b), b,
                                        controls, singles, doubles)
        receipt["dropped_incomplete_constructs"] = dropped
        yield lab, f"{lab}|{cell}", pairs, receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="Original SQL_Dumps.zip from figshare")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--audit", type=Path, required=True)
    args = parser.parse_args()
    checksum = md5(usedforsecurity=False)
    with args.archive.open("rb") as source:
        for chunk in iter(lambda: source.read(1 << 20), b""):
            checksum.update(chunk)
    if checksum.hexdigest() != ARCHIVE_MD5:
        parser.error("SLKB archive does not match the figshare deposit checksum")

    with TemporaryDirectory() as temp, closing(sqlite3.connect(Path(temp) / "counts.sqlite")) as database:
        import_count_tables(args.archive, database)
        database.execute("CREATE INDEX counts_unit ON cdko_sgrna_counts (study_origin, cell_line_origin)")
        labs, parts, units = set(), [], {}
        for lab, unit, pairs, receipt in rebuild(database, STUDIES):
            labs.add(lab)
            units[unit] = receipt
            parts.append(pairs.assign(lab=lab, unit=unit, scale_c=receipt["scale_c"]))
        missing = set(STUDIES.values()) - labs
        if missing:
            parser.error(f"No count rows for the registered SLKB labs {sorted(missing)}")
        write_candidates(parts, units, args.archive, args.output, args.audit)


if __name__ == "__main__":
    main()
