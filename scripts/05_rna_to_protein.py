#Translates an mRNA sequence into its corresponding amino acid chain using the standard codon table.
#Input: NCBI FASTA sequence file

codon_table = {"UUU": "F", "CUU": "L", "AUU": "I", "GUU": "V",
               "UUC": "F", "CUC": "L", "AUC": "I", "GUC": "V",
               "UUA": "L", "CUA": "L", "AUA": "I", "GUA": "V",
               "UUG": "L", "CUG": "L", "AUG": "M", "GUG": "V",
               "UCU": "S", "CCU": "P", "ACU": "T", "GCU": "A",
               "UCC": "S", "CCC": "P", "ACC": "T", "GCC": "A",
               "UCA": "S", "CCA": "P", "ACA": "T", "GCA": "A",
               "UCG": "S", "CCG": "P", "ACG": "T", "GCG": "A",
               "UAU": "Y", "CAU": "H", "AAU": "N", "GAU": "D",
               "UAC": "Y", "CAC": "H", "AAC": "N", "GAC": "D",
               "UAA": "Stop", "CAA": "Q", "AAA": "K", "GAA": "E",
               "UAG": "Stop", "CAG": "Q", "AAG": "K", "GAG": "E",
               "UGU": "C", "CGU": "R", "AGU": "S", "GGU": "G",
               "UGC": "C", "CGC": "R", "AGC": "S", "GGC": "G",
               "UGA": "Stop", "CGA": "R", "AGA": "R", "GGA": "G",
               "UGG": "W", "CGG": "R", "AGG": "R", "GGG": "G" }

with open("data/Human_LYZ.fasta", "r") as f:
    header = ""
    dna = ""
    for line in f:
        if line.startswith(">"):
            header = line.strip()
        else:
            dna += line.strip()
    
                 
print(header)


rna = dna.replace("T", "U")
start = rna.find("AUG")

rna = rna[start:]


protein = ""

for i in range(0, len(rna) -2, 3):
    codon = rna[i : i + 3]
    amino_acid = codon_table[codon]
    if amino_acid == "Stop":
        break
    else:
        protein += amino_acid

print("Protein sequence:", protein)
print("Protein length:", len(protein), "amino acids")


