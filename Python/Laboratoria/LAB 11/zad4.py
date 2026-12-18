import random

# for i in range(5):
#     print(random.choice(["DNA", "RNA", "protein"]))
#     print(random.randint(1, 10))

def mutate(dna: str) -> str:
    """
    Funkcja mutate w sekwencji DNA wprowadzi jedną losową substytucję nukleotydu
    na losowej pozycji. Substytucja musi zmienić nukleotyd
    """
    dna_lst = list(dna)
    random_int = random.randint(0, len(dna_lst) - 1)
    old_nt = dna_lst[random_int]
    choices = ["A", "T", "G", "C"]
    choices.remove(old_nt)
    random_nt = random.choice(choices)
    dna_lst[random_int] = random_nt
    return "".join(dna_lst)
dna = input("Enter a DNA sequence: ")
print(f"Mutated sequence: {mutate(dna)}")