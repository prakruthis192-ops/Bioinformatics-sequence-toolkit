#Transcribes a DNA sequence into mRNA
#Input: NCBI FASTA sequence file

organism = "Homo sapiens"
gene = "tumor protein p53 (TP53), transcript variant 1, mRNA"
accession = "NM_000546.6"

print("Sequence:", organism, "|", gene, "|", accession)

with open("data/human_tumor_protein.fasta", "r") as f:
    dna = ""
    for line in f:
        if not line.startswith(">"):
            dna += line.strip()

rna = dna.replace("T", "U")


print("Transcribed mRNA:", rna)
