#Część 1

human_proteins = {}
with open("Laboratoria/LAB 8/Pliki/UP000005640_9606_human(1).fasta") as file:
  for line in file:
    if line.startswith(">"):
      seq_id = line.strip(">").split()[0]   #same białe znaki, a nie tylko spacje w razie gdyby był TAB
      human_proteins[seq_id] = ""
    else:
      human_proteins[seq_id] += line.strip()
  count = len(human_proteins)
  print(f'Proteins:\t{count:,}')

#Część 2
  total_amino = 0
  for value in human_proteins:
    aminoacids = len(human_proteins[value])
    total_amino += aminoacids
  print(f'Amino acids:\t{total_amino:,}')
#Część 3

  pro_lengths = []
  for SEQ in human_proteins.values():
    pro_lengths.append(len(SEQ))
  mean = total_amino / count
  print(f'Protein length\nmin:\t{min(pro_lengths)}')
  print(f'max:\t{max(pro_lengths)}')
  print(f'mean:\t{mean:.2f}')

#Część 4
  AMINO_ACIDS = "ACDEFGHIKLMNPQRSTVWY"
  #amino_acids = list(AMINO_ACIDS)

  aminoacids = {}
  other = 0
  for seq in human_proteins.values():
    for aa in seq:
      if aa in AMINO_ACIDS:
        # aminoacids
        aminoacids[aa] = aminoacids.get(aa, 0) + 1 # no in cos tam = 0 else += 1
      else:
        other += 1
  print("Composition")
for aa in sorted(aminoacids):
    aa_count = aminoacids[aa]
    aa_percent = (aa_count / total_amino) * 100
    print(f"  {aa:<14}: {aa_count:<10,} ({aa_percent:.3f}%)")

other_percent = (other / total_amino) * 100
print(f"  {'other':<14}: {other:<10,} ({other_percent:.3f}%)")

# Część 5
with open("Laboratoria/LAB 8/Pliki/protein_stats.tsv", "w") as out_file:
  out_file.write("protein_id\tlength\tother_count\tother_percent\n")

  for seq_id in human_proteins:
    seq = human_proteins[seq_id]
    length = len(seq)

    other_count = 0
    for aa in seq:
      if aa not in AMINO_ACIDS:
        other_count += 1

    if length > 0:
      other_percent = (other_count / length) * 100
    else:
      other_percent = 0.0

    out_file.write(f"{seq_id}\t{length}\t{other_count}\t{other_percent:.3f}\n")