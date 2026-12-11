dna = "GGGCTTGTGGCGCGAGCTTCTGAAACTAGGCGGCAGAGGCGGAGCCGCTGTGGCACTGCTGCGCCTCTGCTGCGCCTCGGGTGTCTTTT"
# czy ten string jest potrzebny żeby komenda len działała?

#1. liczba nukleotydów

print("Number of nucleotides: ", len(dna))

#2. Procent nukleotydów G
g_percentage = dna.count("G") / len(dna)*100
print("Percentage of G: ", g_percentage, "%")

#3. Fragment od pozycji 56 do 68
print("Fragment: ", dna[56:68])

#4. Pozycja sekwencji GCGGCAGAG
print("Position: ", dna.find("GCGGCAGAG"))