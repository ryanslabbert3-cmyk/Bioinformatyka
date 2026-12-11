sequences = ["ATGCGT", "ATGCTGA", "TTGGA", "ATGC"]
lengths = []
for seq in sequences:
  lengths.append(len(seq))


print(lengths)
print(sum(lengths))
avarage_lenght = sum(lengths)/len(lengths)
print(avarage_lenght)