#Computes hamming distance(point mutations) between two aligned sequences of equal length
#Input: NCBI FASTA sequences

with open("data/Influenza_HA_2009.fasta", "r") as f:
    header1 = ""
    seq1 = ""
    for line in f:
        if line.startswith(">"):
            header1 = line.strip()
        else:
            seq1 += line.strip()

with open("data/Influenza_HA_1934.fasta", "r") as f:
    header2 = ""
    seq2 = ""
    for line in f:
        if line.startswith(">"):
            header2 = line.strip()
        else:
            seq2 += line.strip()

print("Sequence 1:", header1)
print("Sequence 2:", header2)

if len(seq1) != len(seq2):
    print("Error: Sequences must be the same length!")
else:
    mutations = 0
    for i in range(len(seq1)):
        if seq1[i] != seq2[i]:
            mutations += 1
    percent_diff = (mutations / len(seq1)) * 100
    print("Point mutations (Hamming distance):", mutations)
    print("Sequence divergence:", round(percent_diff, 2), "%")

