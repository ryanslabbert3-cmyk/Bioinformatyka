dna = input("DNA SEQUENCE: ")
dna = dna.upper()			#niewiem czy potrzebne


#1 czy białko może być zsyntetyzowane

if dna.startswith("ATG") and dna.endswith(("TAG", "TGA", "TAA")) and len(dna) % 3 == 0:
	print("Sequence is valid.")
else:
	print("Sequence is invalid.")