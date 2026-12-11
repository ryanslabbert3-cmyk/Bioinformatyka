codons = {
    "ATA": "I", "ATC": "I", "ATT": "I", "ATG": "M", "ACA": "T",
    "ACC": "T", "ACG": "T", "ACT": "T", "AAC": "N", "AAT": "N",
    "AAA": "K", "AAG": "K", "AGC": "S", "AGT": "S", "AGA": "R",
    "AGG": "R", "CTA": "L", "CTC": "L", "CTG": "L", "CTT": "L",
    "CCA": "P", "CCC": "P", "CCG": "P", "CCT": "P", "CAC": "H",
    "CAT": "H", "CAA": "Q", "CAG": "Q", "CGA": "R", "CGC": "R",
    "CGG": "R", "CGT": "R", "GTA": "V", "GTC": "V", "GTG": "V",
    "GTT": "V", "GCA": "A", "GCC": "A", "GCG": "A", "GCT": "A",
    "GAC": "D", "GAT": "D", "GAA": "E", "GAG": "E", "GGA": "G",
    "GGC": "G", "GGG": "G", "GGT": "G", "TCA": "S", "TCC": "S",
    "TCG": "S", "TCT": "S", "TTC": "F", "TTT": "F", "TTA": "L",
    "TTG": "L", "TAC": "Y", "TAT": "Y", "TAA": "*", "TAG": "*",
    "TGC": "C", "TGT": "C", "TGA": "*", "TGG": "W"
}
# Wprowadzona sekwencja DNA przez użytkownika
dna = input("Enter Dna sequence:")
dna = dna.upper()

if len(dna) % 3 == 0:                         # liczba aminokwasów musi być podzielna przez 3
    protein = ""                              # Białko jest puste na początku
    for aminoacid in range(0, len(dna), 3):   #
        codon = dna[aminoacid:aminoacid+3]    #
        protein += codons.get(codon, "")      #
    print(protein)
else:
    print("Invalid DNA sequence")