with open ("Laboratoria/LAB 9/Pliki - lab09/cancer1.txt") as f1:
  cancer1 = set(f1.readlines())     #lista wierszy
with open ("Laboratoria/LAB 9/Pliki - lab09/cancer2.txt") as f2:
  cancer2 = set(f2.readlines())
with open ("Laboratoria/LAB 9/Pliki - lab09/control.txt") as c:
  control = set(c.readlines())

cancer_common = sorted(cancer1 & cancer2 - control)
with open("Laboratoria/LAB 9/Pliki - lab09/common_genes.txt", "w") as file:
  for gene in cancer_common:
    file.write(gene)