# Parses a FASTA file and counts A, C, G, and T nucleotide frequencies.
#Input: NCBI FASTA sequence file

organism = "Homo sapiens"
gene = "hemoglobin subunit beta (HBB), mRNA"
accession = "NM_000518.5"
print("Sequence:", organism, "|", gene, "|", accession)

with open("data/human_hbb.fasta", "r") as f:
    dna = ""
    for line in f:
        if not line.startswith(">"):
            dna += line.strip()

print("Nucleotide counts: Adenine:", dna.count("A"), "Cytosine:", dna.count("C"), "Guanine:", dna.count("G"),"Thymine:", dna.count("T"))

 
