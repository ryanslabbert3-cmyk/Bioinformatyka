weights = {
   "A": 89.0932,
   "C": 121.1582,
   "D": 133.1027,
   "E": 147.1293,
   "F": 165.1891,
   "G": 75.0666,
   "H": 155.1546,
   "I": 131.1729,
   "K": 146.1876,
   "L": 131.1729,
   "M": 149.2113,
   "N": 132.1179,
   "O": 255.3134,
   "P": 115.1305,
   "Q": 146.1445,
   "R": 174.201,
   "S": 105.0926,
   "T": 119.1192,
   "U": 168.0532,
   "V": 117.1463,
   "W": 204.2252,
   "Y": 181.1885
}
#Same aminokwasy
aminoacids = input("Enter a Aminoacids in DNA sequence: ")
aminoacids = aminoacids.upper()
mass = 0
for aminoacid in aminoacids:
    weights[aminoacid] = weights.get(aminoacid, 0) # Andrzej: Tutaj jest nadpisywana w słowniku
                                                   # `weights` masa aminokwasu tą samą masą lub,
                                                   # jeśli aminokwas nie istnieje w słowniku, to
                                                   # tworzony jest on w słowniku z masą 0.
                                                   # Warto nie modyfikować tego słownika i zrobić:
                                                   # mass += weights.get(aminoacid, 0)
    mass += weights[aminoacid]
print(mass, "kDa")            # Andrzej: Brakuje zaokrąglenia masy do dwóch miejsc po przecinku :)