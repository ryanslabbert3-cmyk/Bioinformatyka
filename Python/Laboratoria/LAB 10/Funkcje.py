# ZADANIE 1
def complement(seq: str) -> str :
  
  """
  Funkcja jako argument przyjmuje sekwencję DNA i zwraca sekwencję komplementarną.
  Jeżeli nukleotyd jest inny niż ATGC, komplementary nukleotyd przyjmuje wartość N.
  """
  
  seq = seq.upper()
  complement_dict = {"A" : "T","T" : "A", "G" : "C", "C" : "G", "U" : "N"}
  nucleotides = []
  for nuc in seq:
    nucleotides.append(complement_dict.get(nuc, ""))
  return "".join(nucleotides)

print(complement("ATGC"))


# ZADANIE 2
def reverse_complement(seq: str) -> str :
  
  """
  Funcka reverse_complement jako argument przyjmuje sekwencję DNA i zwraca sekwencję odwrotnie komplementarną.
  """

  return complement(seq)[::-1]

print(reverse_complement("ATGC"))



# ZADANIE 3
dna_lst = ["CTGACT", "GCATAGT", "TAGATTAT", "CGATGTTTA"]
#rcdna_lst = [reverse_complement(seq) for seq in dna_lst]
rcdna_lst = []
for seq in dna_lst:
  rcdna_lst.append(reverse_complement(seq))


print(rcdna_lst)




# ZADANIE 4
def hamming_distance(seq1: str, seq2: str) -> int :
  
  """
  Funkcja przyjmuje jako argumenty dwie sekwencje równej długości
  i oblicza między nimi dystans Hamminga - liczba miejsc (pozycji), na których dwie sekwencje się różnią.
  """

  count_distance = 0
  if len(seq1) == len(seq2):
    for dis in range(0, len(seq1)):
      nc1 = seq1[dis]     # [] bo "dis" jest int
      nc2 = seq2[dis]
      if nc1 != nc2:
        count_distance += 1
  return count_distance


seq1 = "GAGCCTACTAACGGGAT"
seq2 = "CATCGTAATGACGGCCT"
print(hamming_distance(seq1, seq2))


# ZADANIE 5
import random

def lotto() -> set[int]:
  """
  Wielki lotto
  """
  lotto = set()
  while len(lotto) < 6:
      number = random.randint(1, 49)
      lotto.add(number)
  return sorted(lotto)

# ZADANIE 6

Wrong_numbers = []
Ryan = [1, 2, 3, 4, 5, 6]
for i in range(0, 1000000):
   if lotto() == Ryan:
     print(F"Congratulations u have won")
     break

# ZADANIE 7 - dla chetnych
attempt = 0
picked_numbers = [1, 2, 3, 4, 5, 6]
while lotto() != picked_numbers:
  attempt += 1 
else:
   print(F"Congratulations u have won at attempt nr {attempt}")

# ZADANIE 8
def restriction_sites(seq: str, size: int) -> list:
  """
  Zidentyfikuje pozycje początku i końca wszytskich 
  palidnrowmowych sekwencji o podanej dlugosci (size)
  w zadanej sekwencji DNA
  """

  seq = seq.upper()
  nct_lst = []
  for nct in range(len(seq) - size):
    palindrom = seq[nct : nct + size]
    if palindrom == reverse_complement(palindrom):
      nct_lst.append((nct + 1, nct + size, palindrom))

  return nct_lst

print(restriction_sites("TCAATGCATGCGGGTCTATATGCAT", size=4))