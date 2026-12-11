with open("Laboratoria/LAB 7/Pliki/gadsby.txt", "r") as file:
  letter = file.read()
  count = letter.count("e")
  print("Amount of letters 'e' =", count)

  # zad 4
  for character in [".", ",", "?","!", ";", ":", '"', "'", "-", "_", "(", ")", "*"]:
    letter = letter.replace(character, " ")
  words = letter.split()

  print("Words in total:", len(words))

  # zad 5
text = letter.lower()
text = text.split()

dic = {}
for word in text:
  if word not in dic:
    dic[word] = 1
  else:
      dic[word] += 1
with open("Laboratoria/LAB 7/gadsby_words.txt", "w") as out_file:
  for word in sorted(dic.keys()):
    out_file.write(f"{dic[word]} {word}\n")
    print(dic[word], word)