with open("genes.txt") as file:
    lst = [gene.strip() for gene in file if gene.strip() if len(gene) > 6]
print(lst)