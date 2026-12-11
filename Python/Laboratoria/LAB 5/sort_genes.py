genes = input("Enter gene names: ")
genes = genes.replace(",", " ")

genes = genes.split()
genes.sort()
for gene in genes:
  print(gene)