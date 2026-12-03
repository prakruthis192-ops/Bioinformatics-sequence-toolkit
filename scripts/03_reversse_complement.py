#Generates the reverse complement of a DNA strand.
#Input: NCBI FASTA sequence file.

with open("data/human_insulin.fasta", "r") as f:
    dna = ""
    for line in f:
        if not line.startswith(">"):
            dna += line.strip()

#1. Reverse the DNA string
reversed_DNA = dna[::-1]

#2. Dictionary mapping each base to its complement
complement = {"A": "T", "T": "A", "C": "G", "G": "C", "N": "N"}

#3. Build the reverse complement string
rev_comp = ""
for base in reversed_DNA:
    rev_comp += complement.get(base, "N")
    
print("Reverse complement 5' -> 3' (first 60 bp):", rev_comp[:60])
        
