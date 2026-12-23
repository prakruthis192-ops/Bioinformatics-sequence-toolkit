#Estimates expected dominant-phenotype offspring across paired parental genotypes.
#INPUT: NCBI FASTA sequence file

couples = [1, 0, 0, 1, 0, 1]
probs = [1.0, 1.0, 1.0, 0.75, 0.5, 0.0]

print("Parental couple counts:", couples)

expected_dominant = 0

for i in range(6):
    expected_dominant += couples[i] * 2 * probs[i]


print("Expected dominant-phenotype offspring:", expected_dominant)
