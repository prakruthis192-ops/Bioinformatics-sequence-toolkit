#Builds a base frequency profile matrix and consensus sequence from multiple aligned sequences.
#Input: NCBI FASTA sequence

sequences = []
current_seq = ""

with open("data/sarscov2_E_homologs.fasta", "r") as f:
    for line in f:
        if line.startswith(">"):
            if current_seq != "":
                sequences.append(current_seq)
            current_seq = ""
        else:
            current_seq += line.strip()
    if current_seq != "":
        sequences.append(current_seq)

a_counts = []
c_counts = []
g_counts = []
t_counts = []
consensus = ""

for i in range(len(sequences[0])):
    a = 0
    c = 0
    g = 0
    t = 0
    for seq in sequences:
        base = seq[i]
        if base == "A":
            a += 1
        elif base == "C":
            c += 1
        elif base == "G":
            g += 1
        elif base == "T":
            t += 1
    a_counts.append(a)
    c_counts.append(c)
    g_counts.append(g)
    t_counts.append(t)
    max_count = max(a, c, g, t)
    if a == max_count:
        consensus += "A"
    elif c == max_count:
        consensus += "C"
    elif g == max_count:
        consensus += "G"
    elif t == max_count:
        consensus += "T"

print("Consensus:", consensus)
print("A:", *a_counts)
print("C:", *c_counts)
print("G:", *g_counts)
print("T:", *t_counts)


    


                
        
        
        
