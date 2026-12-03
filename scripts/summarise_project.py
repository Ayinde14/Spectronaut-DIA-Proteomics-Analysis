import json
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

summary = json.loads(
    (ROOT / "results" / "analysis_summary.json").read_text()
)

peptides = pd.read_csv(
    ROOT / "results" / "peptide_annotations.csv"
)

print("Spectronaut DIA investigation")
print("-----------------------------")
print("Reported runs:", summary["clinical_runs"])
print("Peptide annotations:", len(peptides))
print("Unique accessions:",
      peptides["UniProt_Accession"].nunique())
print("Quantitative abundance confirmed:",
      summary["quantitative_abundance_confirmed"])
