#Locates all starting positions of a target substring motif within a DNA sequence.
#Input: NCBI FASTA sequence

with open("data/lambda_phage.fasta", "r") as f:
    header = ""
    dna = ""
    for line in f:
        if line.startswith(">"):
            header = line.strip()
        else:
            dna += line.strip()

motif = "GAATTC"
print(header)
print("Genome length:", len(dna))

positions = []

for i in range(len(dna) - len(motif) + 1):
    if dna[i : i + len(motif)] == motif:
        positions.append(i + 1)

print("Motif searched:", motif)
print("Total matches found:", len(positions))
print("Positions (1-based):", positions)
