# DNA Sequence Analyzer 🧬

A Python tool that analyzes DNA sequences and generates visual reports. Built as a bioinformatics project by a Biotechnology undergraduate.

## Features

- **Nucleotide Counter** — counts A, T, G, C bases in any sequence
- **GC Content Calculator** — calculates GC% (important for DNA stability analysis)
- **Complement Strand Generator** — generates the complementary DNA strand
- **Motif Finder** — finds all positions of a target motif in the sequence
- **Bar Chart Visualization** — generates and saves a nucleotide frequency chart using matplotlib

## Demo

```
================================
   DNA Sequence Analyzer v1.0
================================

Enter a DNA sequence (A/T/G/C): ATGCTAGCTAGCTAGCGCGCAT
Enter a motif to search (e.g. ATG): GCT

--- Results ---
Length     : 22 bases
GC content : 54.55%
Counts     : {'A': 5, 'T': 5, 'G': 6, 'C': 6}
Complement : TACGATCGATCGATCGCGCGTA
'GCT' at   : [3, 7, 11]
Chart saved as nucleotide_chart.png
```

## Installation

1. Clone the repository
```bash
git clone https://github.com/riyaasharma1798-del/DNA-sequence-analyzer.git
cd DNA-sequence-analyzer
```

2. Install the required library
```bash
pip install matplotlib
```

3. Run the analyzer
```bash
python dna_analyzer.py
```

## Requirements

- Python 3.x
- matplotlib

## How It Works

| Function | Description |
|---|---|
| `count_nucleotides(sequence)` | Returns a dictionary with counts of A, T, G, C |
| `gc_content(sequence)` | Returns GC percentage rounded to 2 decimal places |
| `complement_strand(sequence)` | Returns the complementary DNA strand (A↔T, G↔C) |
| `find_motif(sequence, motif)` | Returns list of all positions where the motif occurs |
| `plot_nucleotides(counts)` | Generates and saves a bar chart as `nucleotide_chart.png` |

## About

Built by Riya Sharma — 2nd year Biotechnology student learning Python through bioinformatics projects.
