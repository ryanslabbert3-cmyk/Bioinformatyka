dna = input("DNA sequence: ")		#wszystkie warunki trzeba zrobić osobno!!! 
					#za pomocą (if not) 
if not dna.startswith("ATG"):
    print("Start codon is missing.")

if not dna.endswith(("TAG", "TGA", "TAA")):
    print("Stop codon is missing.")

if len(dna) % 3 != 0:
    print("Sequence length is not a multiple of 3.")