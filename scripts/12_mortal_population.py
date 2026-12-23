#Simulates population growth incorporating fixed lifespan constraints
#INPUT: NCBI FASTA sequence file

n = 12
m = 3
ages = [0] * m
ages[0] = 1

print("Month 1:", sum(ages), "pairs")

for month in range(2, n + 1):
    newborns = sum(ages[1:])
    ages = [newborns] + ages[:-1]
    print("Month", month, ":", sum(ages), "pairs")

print("Final living population after", n, "months:", sum(ages), "pairs")
