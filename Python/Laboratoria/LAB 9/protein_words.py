aminoacids = "ACDEFGHIKLMNPQRSTVWY"
aminoacids_set = set(aminoacids.lower())
words = set()
with open ("Laboratoria/LAB 9/Pliki - lab09/english_words.txt") as file:
  english_words = set(file)
  for word in english_words:
    word = word.strip().lower()
    if set(word) <= aminoacids_set and len(word) >= 5:
      words.add(word)

with open("Laboratoria/LAB 9/Pliki - lab09/protein_words.txt", "w") as file:
  for word in sorted.words():
    file.write(word + "\n")

print(f"Found words count: {len(sorted.words())}")
print(sorted(words))
print(f"Longest word length: {max(len(words))}")