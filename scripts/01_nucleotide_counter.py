with open("data/human_hbb.fasta", "r") as f:
    dna = " "
    for line in f:
        if not line.startswith(">"):
            dna += line.strip()

print(dna.count("A"), dna.count("T"), dna.count("G"), dna.count("C"))

