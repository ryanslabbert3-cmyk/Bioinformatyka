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

# klucz do slownika to aminokwas a wartoscia w slowniku to lista kodonow
aminoacids = {}                                    # lista nowych aminokwasow
for codon in codons:                               #
  aminoacid = codons[codon]                        #
  if aminoacid not in aminoacids:                  #
    aminoacids[aminoacid] = []                     #
  aminoacids[aminoacid].append(codon)

#print(aminoacids)
for aminoacid in sorted(aminoacids):               #sortowanie i print nowego slownika  z lista
  print(f"{aminoacid} {' '.join(sorted(aminoacids[aminoacid]))}")


# Andrzej: Bardzo dobrze!

#  for aminoacid in codons:
#  print(aminoacid, codons[aminoacid])

#print(codons.keys(), codons.values())