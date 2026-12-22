#Identifies the longest common shared motif across a collection of sequences
#Input: NCBI FASTA sequence file

sequences = []
current_seq = ""

with open ("data/dengue2_capsid_homologs.fasta", "r") as f:
    for line in f:
        if line.startswith(">"):
            if current_seq != "":
                sequences.append(current_seq)
            current_seq = ""
        else:
            current_seq += line.strip ()
    if current_seq != "":
        sequences.append(current_seq)

print("Sequences loaded:", len(sequences))
print("Length of first sequence:", len(sequences[0]))

shortest = min(sequences, key=len)
longest_motif = ""

for i in range(len(shortest)):
    for j in range(i + 1, len(shortest) + 1):
        motif = shortest[i:j]
        if len(motif) > len(longest_motif):
            in_all = True
            for seq in sequences:
                if motif not in seq:
                    in_all = False
                    break
            if in_all == True:
                longest_motif = motif

print("Longest shared motif:", longest_motif)
print("Motif length:", len(longest_motif), "bp")
                
