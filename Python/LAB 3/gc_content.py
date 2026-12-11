dna = input("ENTER A DNA SEQUENCE: ")
dna = dna.upper()
if dna:
	percent = (dna.count("C") + dna.count("G")) / len(dna)*100

	print("Udział procentowy G i C: ", percent, "%")
	if percent > 60:
		print("GC-rich region")
	elif 40 <= percent and percent <= 60:
		print("Moderate GC region")
	else:
		print("AT-rich region")
else:
	print("Error empty sequence")
