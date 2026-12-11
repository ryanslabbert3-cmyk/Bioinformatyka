sequences = ["ATGCGT", "ATG", "ATGCTGA", "TTGGA", "A"]
min_length = int(input("Podaj minimalną długość sekwencji: "))
for seq in sequences:
  if len(seq) >= min_length:
    print(seq)

# Zadanie 6
#lst = [1, 3, 4, 6]
# lst.pop()
# lst.extend([5, 3])
# lst.reverse()
# lst.remove(5)
# lst.sort()
# lst.append(4)

# print(lst)