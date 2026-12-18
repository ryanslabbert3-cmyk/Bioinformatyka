def complement(dna):
    """Return a complementary DNA sequence"""
    d = {"A": "T", "C": "G", "G": "C", "T": "A"}
    cdna = [d.get(nt, "N") for nt in dna.upper()]
    return "".join(cdna)
dna = "ACTAGCTATC"
print(complement(dna))