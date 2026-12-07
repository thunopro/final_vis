"""Step 1c — Official statistics (download once; files are kept if present).
B  NSF/NCSES Science & Engineering Indicators 2026 (NSB-SEP-2026-1, May 2026): S&E articles from Scopus,
   world and countries 2002–2024 (tables + figure data, xlsx).
D  World Bank WDI (world aggregates): S&T journal articles (IP.JRN.ARTC.SC, from NSF), researchers in R&D
   per million (SP.POP.SCIE.RD.P6, from UNESCO-UIS), R&D spending % GDP (GB.XPD.RSDV.GD.ZS), population.
   Our World in Data mirrors of the same series by country (csv).
E  Stanford AI Index 2025 public data, chapter 1 Research & Development: shared as a Google Drive folder;
   downloaded with `gdown --folder` (see AI_INDEX_FOLDER)."""
import zipfile
import requests
from paths import NSF, WB, AIINDEX

NSF_BASE = "https://ncses.nsf.gov/pubs/nsbsep20261/assets/"
WB_IND = ["IP.JRN.ARTC.SC", "SP.POP.SCIE.RD.P6", "GB.XPD.RSDV.GD.ZS", "SP.POP.TOTL"]
OWID = ["scientific-and-technical-journal-articles", "researchers-in-rd-per-million-people",
        "research-and-development-expenditure-of-gdp"]
AI_INDEX_FOLDER = "https://drive.google.com/drive/folders/1AxxxL9-AsaeMdDKtTNHCR1KqEJTsHCod"
UA = {"User-Agent": "Mozilla/5.0 (course project)"}


def fetch(url, path):
    if path.exists():
        return
    r = requests.get(url, headers=UA, timeout=180); r.raise_for_status(); path.write_bytes(r.content)


def main():
    fetch(NSF_BASE + "nsbsep20261-tables.zip", NSF / "nsf_sei2026_tables.zip")
    fetch(NSF_BASE + "nsbsep20261-figures.zip", NSF / "nsf_sei2026_figures.zip")
    for z, names in [("nsf_sei2026_tables.zip", ["tabs017"]), ("nsf_sei2026_figures.zip", ["fig005", "fig029"])]:
        with zipfile.ZipFile(NSF / z) as f:
            for m in f.namelist():
                if any(m.endswith(f"nsbsep20261-{n}.xlsx") for n in names) and not (NSF / m.split("/")[-1]).exists():
                    (NSF / m.split("/")[-1]).write_bytes(f.read(m))
    for ind in WB_IND:
        fetch(f"https://api.worldbank.org/v2/country/WLD/indicator/{ind}?format=json&per_page=100&date=2010:2025",
              WB / f"wb_{ind}.json")
    for s in OWID:
        fetch(f"https://ourworldindata.org/grapher/{s}.csv?v=1&csvType=full&useColumnShortNames=false", WB / f"owid_{s}.csv")
    if not any(AIINDEX.iterdir()):
        print("AI Index: run  python -m gdown --folder", AI_INDEX_FOLDER, "-O", AIINDEX)
    print("official data ready")


if __name__ == "__main__":
    main()
