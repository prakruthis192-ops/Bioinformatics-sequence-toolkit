#Calculates GC percentage across FASTA records to compare sequence composition
#Input: NCBI FASTA sequence file

files = [
    "data/Ecoli_lac.fasta",
    "data/falciparum_gene.fasta",
    "data/Mycobacterium_TB.fasta"]

highest_gc = 0
highest_seq = ""

for file_name in files:
    with open(file_name, "r") as f:
        header = ""
        dna = ""
        for line in f:
            if line.startswith(">"):
                header = line.strip()
            else:
                    dna += line.strip()
    print(header)
    print("Length:", len(dna))
    
    g_count = dna.count("G")
    c_count = dna.count("C")
    gc_percent = ((g_count + c_count) / len(dna)) * 100

    print("GC content:", round(gc_percent, 2), "%")
    print()
    
    if gc_percent > highest_gc:
        highest_gc = gc_percent
        highest_seq = header

print("Highest GC content is in:", highest_seq, "with", round(highest_gc, 2), "%")

        

    

    
