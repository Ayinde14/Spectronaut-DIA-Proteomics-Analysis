# Exploratory Forensic Analysis of a Spectronaut SNE Proteomics File

## Abstract

Data-independent acquisition (DIA) proteomics workflows generate
large datasets containing peptide and fragment-ion information.
This project investigates the internal structure of a large
Spectronaut SNE file associated with a clinical DIA proteomics
experiment involving 55 reported runs.

A binary investigation was conducted using Python in Google Colab.
The work included archive inspection, full-file keyword scanning,
selected-region examination, peptide annotation identification,
record-boundary investigation, and exploratory analysis of
fragment-like entries.

Seventeen peptide annotations were identified in an inspected
16 KB region. Fifty-three entries passed an exploratory structural
filter. Candidate mass-to-charge values showed close agreement
with theoretical singly charged b/y fragment masses.

However, the meaning of several binary fields remains unresolved,
and sample-specific protein abundance has not been confirmed.
The findings therefore represent preliminary structural evidence,
not a validated quantitative proteomics analysis.

## 1. Background

DIA proteomics acquires fragment-ion information across broad
precursor mass windows. Computational software processes these
measurements to infer peptide identities and quantitative
information.

Spectronaut is used in DIA proteomics workflows. Its SNE output
is a software-specific data structure, and interpreting an
unfamiliar binary representation requires careful validation.

The present investigation was initiated to determine whether
useful peptide-related and quantitative information could be
recovered from a large clinical SNE file.

## 2. Aim

To investigate the internal binary structure of a Spectronaut
DIA proteomics file and assess the feasibility of recovering
validated peptide and protein-level quantitative information.

## 3. Objectives

1. Identify the relevant SNE file within the source archive.
2. Examine metadata and processing-related information.
3. Perform a full-file keyword scan.
4. Inspect selected binary regions.
5. Identify peptide-related annotations.
6. investigate recurring record boundaries.
7. Examine candidate fragment-ion fields.
8. Compare candidate m/z values with theoretical fragment masses.
9. Evaluate whether quantitative abundance can be established.

## 4. Dataset and provenance

The investigation concerns a clinical Spectronaut DIA dataset.

Source project: iProX IPX0012626000
Subproject: IPX0012626001

Source archive: DZLM2023080800_raw.tar

Archive size: 178,759,157,760 bytes.

SNE filename:
20230913_090043_DZLM2023080800-0912.sne

SNE file size: 36,258,935,598 bytes.

SNE metadata SHA1:
5f22db73fd6b99e3182a6b7b47a97bd6d103d177

Reported clinical runs: 55.

A human FASTA database was previously identified:
uniprot-Homo sapiens-9606-2023.2.1.fasta

It contained 20,405 reviewed human protein records.

The original archive, SNE file, and clinical sample-level
metadata are not distributed in this repository.

## 5. Methods

### 5.1 Archive inspection

The source archive was indexed to identify its contents,
including the SNE member and associated files.

### 5.2 Full-file keyword scanning

The SNE file was scanned for selected text terms associated
with quantification and protein reporting.

Recorded keyword counts:

| Keyword | Count |
|---|---:|
| MaxLFQ | 7 |
| Protein Quantity | 0 |
| Precursor Quantity | 0 |
| Peptide Quantity | 0 |
| Intensity | 12 |
| Abundance | 6 |
| Quantification | 50 |
| Normalization | 14 |
| Protein Group | 13 |

These are text-search counts only. They do not establish
that corresponding quantitative values are recoverable.

### 5.3 Binary-region inspection

Selected regions of the SNE file were examined for readable
annotations and recurring binary patterns.

A 16 KB region near the 10 MiB position contained 17
peptide-related annotations.

### 5.4 Record-boundary investigation

For the 17 annotations, a recurring relationship was observed
between a 32-bit little-endian field located eight bytes before
an annotation and the distance to the next annotation.

The relationship was observed across all 16 transitions
between consecutive annotations in the selected region.

This is preliminary evidence of record structure and does not
yet establish a universal record-boundary rule.

### 5.5 Fragment-like entry selection

An exploratory structural filter identified 53 entries.

The filter used:
- A 32-bit field equal to 668.
- Metadata bytes matching 00 02 00 or 00 02 01.
- A candidate intensity-like floating-point value between 0 and 100.
- A candidate m/z-like floating-point value between 100 and 2000.

This filter is heuristic and has not been validated as a
general-purpose parser.

### 5.6 Binary-field correlation analysis

Two 16-bit components from an unidentified four-byte field
were examined.

Observed exploratory correlations:

| Comparison | Pearson correlation |
|---|---:|
| First component vs candidate m/z | 0.1346 |
| First component vs candidate intensity-like value | 0.0530 |
| Second component vs annotation numeric value | -0.2231 |

These weak correlations do not establish the meaning of
the fields.

## 6. Results

### 6.1 Peptide annotations

Seventeen peptide annotations were identified:

| Peptide | UniProt accession |
|---|---|
| ARAEEAEAQKR | Q15149 |
| FHIGNEK | Q15389 |
| NSLLEHK | Q15389 |
| KLVEESR | Q15404 |
| LQILSLR | Q15404 |
| LYGKPIR | Q15427 |
| LFLVNNK | Q15435 |
| FGGPVHHQAQR | Q15717 |
| ILQVSFK | Q15717 |
| KVTELLR | Q15833 |
| FFSPLQK | Q16698 |
| QLQLSPR | Q460N5 |
| AMELAVAR | Q4G0X9 |
| QQNTIQK | Q4KMG0 |
| FANHGFK | Q4LDE5 |
| LIIHGFR | Q53H76 |
| MATASAPGR | Q53RD9 |

These are peptide annotations observed in one selected region.
They must not be interpreted as a complete dataset-wide
protein identification list.

### 6.2 Candidate fragment masses

Candidate m/z values showed close numerical agreement with
theoretical singly charged b/y fragment masses.

This supports the possibility that the selected entries
represent fragment-related information.

It does not independently establish the precise software
semantics of every field or prove sample-specific quantification.

### 6.3 Quantitative abundance

A validated sample-specific protein abundance matrix has
not been recovered.

The presence of words such as intensity, abundance, or
quantification in a binary file is not sufficient evidence
that the corresponding values have been identified.

## 7. Discussion

The investigation demonstrates that selected regions of the
SNE file contain structured peptide-related annotations
and recurring fragment-like binary records.

The relationship between annotation positions and nearby
binary fields provides a useful starting point for further
structural analysis.

The theoretical fragment-mass agreement is encouraging,
but the current approach remains exploratory. A validated
parser would require testing across independent regions,
comparison with authoritative software outputs, and
confirmation of field semantics.

A supported Spectronaut report export is an important
alternative route for obtaining quantitative protein data.

## 8. Limitations

1. Only selected binary regions have been structurally examined.
2. The binary format has not been fully decoded.
3. The 53-entry filter is heuristic.
4. The annotation numeric value has not been interpreted.
5. The two 16-bit components have unknown meanings.
6. Sample-specific quantitative abundance has not been confirmed.
7. The relationship between 55 reported runs and the clinical
   sample audit requires further reconciliation.
8. The original source archive could not be consistently retrieved
   through the attempted remote download route.

## 9. Future work

1. Investigate the semantics of the unidentified binary fields.
2. Test record-boundary relationships in independent regions.
3. Compare candidate entries with supported Spectronaut exports.
4. Obtain a validated protein-group quantity report.
5. Reconcile sample metadata and quality-control information
   using authorized private records.
6. Validate quantitative measurements before downstream
   statistical comparisons.
7. Develop a reproducible and documented parsing workflow.

## 10. Conclusion

This preliminary investigation identified peptide-related
annotations and structurally consistent fragment-like entries
within a selected region of a large Spectronaut SNE file.

The results provide a foundation for continued investigation
of the binary format and quantitative data recovery.

However, the work has not yet established a validated
sample-specific protein abundance matrix. Further validation
and supported software reporting are required before
biological or clinical quantitative conclusions can be made.
