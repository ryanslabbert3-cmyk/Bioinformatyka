dna = "AGCCCGATGCTTAAACGTAGATTTTCC"
counts = {}

for i in range(len(dna) - 1):             #usuwamy ostatni poniewaz jest nie parzysta
                                          # Andrzej: Niezależnie czy długość jest parzysta
                                          # czy nie, ustawiamy range o jeden znak mniej
                                          # niż długość, ponieważ wiersz niżej dodajemy
                                          # dwa znaki żeby wyciąć do końca (mieć do wycinać)
  dinucleotide = dna[i : i + 2]
  if dinucleotide not in counts:
    counts[dinucleotide] = 1
  else:
    counts[dinucleotide] += 1

for dinucleotide in sorted(counts.keys()):
    print(dinucleotide, counts[dinucleotide], round(counts[dinucleotide] / (len(dna) - 1) * 100, 1))
# Andrzej: Ten ostatni print fajnie mieć w f-stringu i bez round.