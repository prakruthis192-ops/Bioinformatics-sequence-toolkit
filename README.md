# Bioinformatics Sequence Toolkit

## Overview 
A collection of foundational Python scripts written from scratch to perform core biological sequence analysis and population genetics calculations. Scripts are built using standard Python libraries and tested on real nucleotide sequences retrieved from NCBI (such as Human *HBB*, accession 'NM_000518.5).

## Directory Structure
* 'data/' - Reference FASTA sequences downloaded from NCBI.
* 'scripts/ - Standalaone Python scripts for sequence manipulation, motif discovery, and inheritance modeling.

## Planned & Completed Scripts

### Sequence Manipulation & Composition
* [x] `01_nucleotide_counter.py` - Parses a FASTA file and counts total 'A', 'C', 'G' and 'T' bases.
* [x] `02_dna_to_rna.py` - Transcribes a coding DNA sequence into mRNA (`T` to `U`).
* [x] `03_reverse_complement.py` — Generates the reverse complement of a DNA strand.
* [ ] `04_gc_content.py` — Calculates GC percentage across FASTA records to compare sequence composition.
* [ ] `05_rna_to_protein.py` — Translates an mRNA sequence into its corresponding amino acid chain using the standard codon table.

### Mutation, Motifs & Sequence Graphs
* [ ] `06_point_mutations.py` — Computes Hamming distance (point mutations) between two aligned sequences of equal length.
* [ ] `07_motif_finder.py` — Locates all starting positions of a target substring motif within a DNA sequence.
* [ ] `08_consensus_profile.py` — Builds a base frequency profile matrix and consensus sequence from multiple aligned sequences.
* [ ] `09_shared_motif.py` — Identifies the longest common shared motif across a collection of sequences.
* [ ] `10_overlap_graphs.py` — Constructs a directed overlap graph ($O_k$) based on matching sequence prefixes and suffixes.

### Population Dynamics & Mendelian Genetics
* [ ] `11_recurrence_growth.py` — Models population growth using recurrence relations.
* [ ] `12_mortal_population.py` — Simulates population growth incorporating fixed lifespan constraints.
* [ ] `13_mendelian_probability.py` — Calculates the probability of dominant phenotype inheritance given genotype counts.
* [ ] `14_expected_offspring.py` — Estimates expected dominant-phenotype offspring across paired parental genotypes.

## Usage
Run any script from the root directory using Python 3:
```bash
python3 scripts/01_nucleotide_counter.py
```
