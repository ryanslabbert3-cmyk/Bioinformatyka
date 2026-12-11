"""
Proszę pana o sprawdzenie tego kodu na dole niewiem czy moge cos jeszcze dodać aby ten
kod działał poprawnie czy np wyrzucał ERROR w jakims punkcie zamiast tego printowac,
z gory dziekuje
nie skonczylem zadan 5-8 na to umowilismy sie z chlopakami na weekend ;)
"""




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

cdna = complement("ACTG")
print(cdna)



# ZADANIE 2
def reverse_complement(seq: str) -> str :
  
  """
  Funkcja reverse_complement jako argument
  przyjmujesekwencję DNA i zwraca sekwencję
  odwrotnie komplementarną.
  """

  return complement(seq)[::-1]

rcdna = reverse_complement("ACTG")
print(rcdna)



# ZADANIE 3
dna_lst = ["CTGACT", "GCATAGT", "TAGATTAT", "CGATGTTTA"]
#rcdna_lst = [reverse_complement(seq) for seq in dna_lst]       też działa ale tego jeszcze nie znamy ;)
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
    for dis in range(0, len(seq1)):                 # [] bo "dis" jest int
      if seq1[dis] != seq2[dis]:
        count_distance += 1
  return count_distance


seq1 = "GAGCCTACTAACGGGAT"
seq2 = "CATCGTAATGACGGCCT"
distance = hamming_distance(seq1, seq2)
print(distance)