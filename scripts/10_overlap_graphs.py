#Constructs a directed overlap graph based on matching sequence prefixes and suffixes
#INPUT: NCBI FASTA sequence file

records = {}
current_id = ""

with open("data/staph_16s_reads.fasta", "r") as f:
    for line in f:
        if line.startswith(">"):
            current_id = line[1:].split()[0]
            records[current_id] = ""
        else:
            records[current_id] += line.strip()

print("Reads loaded:", len(records))
print("Accession IDs:", list(records.keys()))

k = 3
edge_count = 0

print("Directed Overlap Edges(0_3):")

for id1, seq1 in records.items():
    for id2, seq2 in records.items():
        if id1 != id2:
            if seq1[-k:] == seq2[:k]:
                print(id1, "->", id2)
                edge_count += 1

print("Total overlap edges found:", edge_count)
