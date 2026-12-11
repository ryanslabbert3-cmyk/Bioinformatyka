with open("Laboratoria/LAB 7/Pliki/english_words.txt") as file:
  for content in file:
    word = content.strip()
    if (
        len(word) >=5
        and
        word == word[::-1]
      ):
     print(word)