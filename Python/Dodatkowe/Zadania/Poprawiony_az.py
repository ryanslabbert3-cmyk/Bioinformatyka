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



# ZADANIE 2
def reverse_complement(seq: str) -> str :
  
  """
  Funkcja reverse_complement jako argument przyjmuje sekwencję DNA i zwraca sekwencję odwrotnie komplementarną.
  """

  return complement(seq)[::-1]




# ZADANIE 3
dna_lst = ["CTGACT", "GCATAGT", "TAGATTAT", "CGATGTTTA"]
#rcdna_lst = [reverse_complement(seq) for seq in dna_lst]
rcdna_lst = []
for seq in dna_lst:
  rcdna_lst.append(reverse_complement(seq))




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


# ========================================
# INTERAKTYWNE DLA UŻYTKOWNIKA
# ========================================

usr_input = input(f"Podaj sekwencję DNA: ")
usr_input = usr_input.upper()

print(f"\nSekwencja wejściowa: {usr_input}")
print(f"Sekwencja Komplementarna: {complement(usr_input)}")
print(f"Odwrotnie Komplementarna: {reverse_complement(usr_input)}")

decision = input("Czy chcesz policzyc dystans Humminga z inną sekwencją?\n type(yes/no)")
decision = decision.lower()

if decision == "yes":
    usr_input_2 = input("Podaj drugą sekwencję DNA: ")
    usr_input_2 = usr_input_2.upper()
    
    if len(usr_input) == len(usr_input_2):
        result = hamming_distance(usr_input, usr_input_2)
        print(f"Dystans Hamminga wynosi: {result}")
    else:
        print("---Błąd, Sekwencje mają różną długość---")



def hamming_distance(seq1: str, seq2: str) -> int:
    """Return the Hamming distance between two sequences.

    The Hamming distance is the number of positions at which the
    sequences differ.

    Raises:
        ValueError: If the sequences have different lengths.
    """
    if len(seq1) != len(seq2):
        raise ValueError("Both sequences must have the same length.")

    distance = 0
    for i in range(len(seq1)):
        if seq1[i] != seq2[i]:
            distance += 1

    return distance

# My możemy ten wyjątek obsłużyć podczas wywoływania funkcji:

try:
    distance = hamming_distance("ACGT", "ACG")
except ValueError as error:
    print("Error: Hamming distance could not be calculated.")
    print(error)
else:
    print(f"Hamming distance: {distance}")


# Blok else wykona się tylko wtedy, gdy funkcja zakończy się bez wyjątku.

# Jeszcze na koniec jeden tip: jeśli chcemy pisać bardzo ładny kod
# to starajmy się żeby długość wiersza kodu nie przekraczała 80 znaków.
# GoogleColab nawet pokazuje taką pionową linię jak wiersz ma więcej niż
# 80 znaków. Warto narzucić sobie ten nawyk - bo powstrzymuje nas
# od pakowania wszystkiego do jednego wiersza.
