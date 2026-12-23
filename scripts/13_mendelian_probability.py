#Calculates the probability of dominant phenotype inheritance given genotype counts.
#INPUT: NCBI FASTA sequence file

k = 2
m = 2
n = 2
total = k + m + n

print("Genotype counts (AA, Aa, aa):", k, m, n)
print("Total population:", total)

total_pairs = total * (total - 1)
aa_from_mm = (m * (m -1) / total_pairs) * 0.25
aa_from_mn = (2 * m * n / total_pairs) * 0.5
aa_from_nn = (n * (n - 1) / total_pairs) * 1.0
dominant_prob = 1 - (aa_from_mm + aa_from_mn + aa_from_nn)

print("Probability of dominant phenotype:", round(dominant_prob, 5))
