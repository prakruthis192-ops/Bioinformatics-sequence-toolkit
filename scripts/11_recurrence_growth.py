#Models population growth using recurrence relations.
#INPUT: NCBI FASTA sequence file

n = 12
k = 3

prev2 = 1
prev1 = 1

print("Generation 1:", prev2, "pairs")
print("Generation 2:", prev1, "pairs")

for gen in range(3, n + 1):
    current = prev1 + (k * prev2)
    print("Generation", gen, ":", current, "pairs")
    prev2 = prev1
    prev1 = current

print("Final population after", n, "generations:", prev1, "pairs")
