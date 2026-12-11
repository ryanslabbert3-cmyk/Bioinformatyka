with open("Laboratoria/LAB 7/Pliki/Escherichia_coli.tsv") as file:
  ls_length = []
#file.readline()       #odczytujemy pierwasza linie( czyli nasze naglowki)
  for genes in file:
    if not genes.startswith("#"):     # i wtedy nie ma instrukcji "if"
      columns = genes.split()
      start = int(columns[1])
      end = int(columns[2])
      length = end - start + 1
      ls_length.append(length)
  print(min(ls_length))
  print(max(ls_length))
  print(sum(ls_length)/len(ls_length))