# Spectronaut DIA Proteomics Analysis

## Exploratory Binary Analysis and Quantitative Data Recovery
### A 55-run Clinical DIA Proteomics Dataset

This repository documents an exploratory investigation of a large
Spectronaut SNE file generated during a clinical data-independent
acquisition (DIA) proteomics experiment.

The project investigates the internal structure of the SNE file,
peptide annotations, fragment-like records, and the possibility of
recovering quantitative protein measurements.

## Research objectives

1. Investigate the structure of a large Spectronaut SNE file.
2. Identify peptide-related annotations.
3. Examine recurring binary record structures.
4. Compare candidate fragment m/z values with theoretical b/y ions.
5. Investigate unidentified binary fields.
6. Establish a reliable route to quantitative data recovery.

## Dataset overview

- Source: Clinical Spectronaut SNE
- Reported clinical runs: 55
- SNE file size: approximately 36.26 GB
- Peptide annotations examined in selected region: 17
- Structurally consistent fragment-like entries: 53
- Human FASTA records previously identified: 20,405

The original SNE file and clinical archive are not included.

## Preliminary findings

- A full-file keyword scan was completed.
- Seventeen peptide annotations were identified in an inspected region.
- Fifty-three entries passed an exploratory structural filter.
- Candidate m/z values showed close agreement with theoretical
  singly charged b/y fragment masses.
- The annotation numeric field remains uninterpreted.
- Two 16-bit binary components were investigated, but their
  biological or software meaning has not been established.
- Sample-specific protein abundance has not been confirmed.

## Important scientific distinction

The 17 peptide annotations are observations from a selected
binary region. They are not evidence of differential expression,
biomarker status, or protein abundance.

The 53 fragment-like entries were selected using a heuristic
structural filter. They are not yet the output of a validated
general-purpose SNE parser.

## Repository structure

- `results/`: verified summary data and peptide annotations
- `notebooks/`: exploratory analysis notebook
- `scripts/`: reusable analysis scripts
- `docs/`: methodology and limitations
- `data/`: data-access and provenance documentation
- `archive_index/`: archive-index documentation
- `quality_control/`: documentation of excluded sensitive audit data

## Computational environment

The investigation used Python in Google Colab, with binary
inspection, JSON processing, CSV handling, and exploratory
numerical analysis.

## Current limitations

A validated sample-by-protein quantitative matrix has not yet
been recovered. The original SNE binary format has not been
fully decoded.

## Next steps

1. Establish the meaning of unidentified binary fields.
2. Validate record boundaries across additional regions.
3. Obtain a supported Spectronaut report export.
4. Recover and validate protein-level quantities.
5. Reconcile run metadata and quality-control records privately.
6. Perform downstream statistical analysis only after quantitative
   data and sample metadata have been validated.

## Research status

Exploratory investigation in progress.

## Author

Salam Qadri Opeyemi

GitHub: https://github.com/Ayinde14/
