seq = input("Enter a DNA sequence: ")

# ATGCAATC  <-- sekwencja użytkownika
# GATTGCAT  <-- sekwencja (odwrotnie) komplementarna
i = seq[::-1]
for base in i:
  if base == "A":
    print("T", end="")
  elif base == "T":
    print("A", end="")
  elif base == "G":
    print("C", end="")
  else:
    print("G", end="")