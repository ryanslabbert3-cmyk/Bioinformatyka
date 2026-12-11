dna = input("ENTER A DNA SEQUENCE: ")
n = int(input("Tail length: "))

if len(dna) >= n:
	print(dna[-n:])		#Czemu dwukropek potrzebny?  !!!!! spytac w piatek
else:
	print("Error: sentence too short")