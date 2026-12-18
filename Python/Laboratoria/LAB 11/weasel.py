import random
def hamming_distance(seq1: str, seq2: str) -> int :
  
  """
  Funkcja przyjmuje jako argumenty dwie sekwencje równej długości
  i oblicza między nimi dystans Hamminga - liczba miejsc (pozycji), na których dwie sekwencje się różnią.
  """

  count_distance = 0
  if len(seq1) == len(seq2):
    for dis in range(0, len(seq1)):
      nc1 = seq1[dis]
      nc2 = seq2[dis]
      if nc1 != nc2:
        count_distance += 1
  return count_distance

def mutate(dna: str, alphabet = ["A", "T", "G", "C"]) -> str:
    
    """
    Funkcja mutate w sekwencji DNA wprowadzi jedną losową substytucję nukleotydu
    na losowej pozycji. Substytucja musi zmienić nukleotyd
    """
    
    dna_lst = list(dna)
    random_int = random.randint(0, len(dna_lst) - 1)
    old_nt = dna_lst[random_int]
    alphabet = alphabet[:]
    alphabet.remove(old_nt)
    random_nt = random.choice(alphabet)
    dna_lst[random_int] = random_nt
    return "".join(dna_lst)

alphabet = ["A", "B", "C", "D", "E", "F", "G",
            "H", "I", "J", "K", "L", "M", "N",
            "P", "Q", "R", "S", "T", "U", "V",
            "W", "X", "Y", "Z", " "]
seq = "".join([random.choice(alphabet) for i in range(28)])
for i in range(100):
  mutated_seq = mutate(seq, alphabet)
  print(mutated_seq)