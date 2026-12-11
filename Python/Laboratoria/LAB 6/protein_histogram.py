protein = input("Enter a protein sequence: ")
protein = protein.upper()

aminoacid_count = {}                            # Aminowkasy są puste
for aminoacid in protein:                       #
    if aminoacid not in aminoacid_count:        # jezeli nie ma tworzy i daje wartosc 1
        aminoacid_count[aminoacid] = 1          #
    else:                                       # jezeli istenije dodaje 1
        aminoacid_count[aminoacid] += 1
print(aminoacid_count)