# ==============================
# Projekt w programie Python
# ==============================

# Podstawy funkcji wzięte z Lab 10

complement_dict = {"A" : "T", "C" : "G", "G" : "C",
                   "T" : "A", "R" : "Y", "Y" : "R",
                   "S" : "S", "W" : "W", "K" : "M",     #Słownik rozwinięty o tabelkę
                   "M" : "K", "B" : "V", "V" : "B",
                   "D" : "H", "H" : "D", "N" : "N"}


# ============================
#         Complement
# ============================

def complement(seq: str) -> str :
  
  """
  Funkcja jako argument przyjmuje sekwencję DNA
  i zwraca sekwencję komplementarną. Rozwinięte o
  symbole niejednoznaczne IUPAC
  """
  
  seq = seq.upper()
  nucleotides = []
  for nuc in seq:
    nucleotides.append(complement_dict.get(nuc, ""))
  return "".join(nucleotides)

# ============================
#      Reverse Complement
# ============================
seq = "ATCGATCG"
def reverse_complement(seq: str) -> str :
  
  """
  Funkcja reverse_complement jako argument
  przyjmujesekwencję DNA i zwraca sekwencję
  odwrotnie komplementarną.
  """

  return complement(seq)[::-1]
print(seq)
print(complement(seq))
print(reverse_complement(seq))
# ============================
#            DTR
# ============================

def longest_dtr(seq: str, min_len: int) -> str :
   
    """
    DTR — direct terminal repeat
    Na obu końcach występuje identyczna sekwencja w
    tej samej orientacji.

    Przykład kontigu: ACGATTTTGATACGA.

    Początek	Fragment środkowy	Koniec
    ACGA	    TTTTGAT	            ACGA
    Jest to DTR o sekwencji ACGA i długości 4 nt.
    Skrót nt oznacza nukleotydy.
    """

    seq = seq.upper()
    max_len = len(seq) // 2

    for nct in range(max_len, min_len - 1, -1):
        start = seq[:nct]
        end = seq[-nct:]                            # chcemy znaleźć od największej troche
        if start == end:                            # jak z cięciem kartki, szybciej sie tnie 
            return start                            # niż klei

    return None


# ============================
#            ITR
# ============================

def longest_itr(seq: str, min_len: int) -> str :
   
    """
    ITR — inverted terminal repeat
    Fragment na końcu jest odwrotnie komplementarny
    do fragmentu z początku.

    Przykład kontigu: ACGATTTTGATTCGT.

    Początek	Fragment środkowy	Koniec
    ACGA	    TTTTGAT	            TCGT
    Odwrotnym komplementem ACGA jest TCGT. Jest to
    więc ITR długości 4 nt. W wynikach jako tr_seq
    zapisujemy zawsze fragment z początku kontigu, tutaj ACGA.
    """

    seq = seq.upper()
    max_len = len(seq) // 2

    for nct in range(max_len, min_len - 1, -1):
        start = seq[:nct]
        end = seq[-nct:]
        if start == reverse_complement(end):            # <---- różnica między funkcjami
            return start                                # longest(dtr i itr)

    return None


# ============================
#          Find Repeat
# ============================

def  find_repeat(seq: str, min_dtr: int, min_itr: int) -> str :
    """
    Wyszukuje najdłuższe powtórzenie terminalne DTR lub ITR w sekwencji DNA.
    Jeśli wykryto oba typy, wybiera dłuższe (przy remisie wybiera DTR).

    Argumenty:
        seq: sekwencja nukleotydowa.
        min_dtr: minimalna wymagana długość DTR.
        min_itr: minimalna wymagana długość ITR.
    """

    dtr = longest_dtr(seq, min_dtr)
    itr = longest_itr(seq, min_itr)

    if dtr == None and itr == None :
        return None
    elif dtr == None :                              # <----- nie używany len 
        return (f"ITR --> {itr}")                      # ponieważ len(None) wyrzuci błąd
    elif itr == None :                              # wszedzie gdzie jest None!!!
            return (f"DTR --> {dtr}")
    elif len(dtr) >= len(itr) :
        return (f"DTR --> {dtr}")
    else:
        return (f"ITR --> {itr}")




print(find_repeat("ACGATTTTGATACGA", 2, 5))

