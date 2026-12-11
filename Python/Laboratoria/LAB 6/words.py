text = "The first rule of Fight Club is you do not talk about Fight Club"
text = text.lower()
text = text.split()

info = {}
for word in text:
  if word not in info:
    info[word] = 1
  else:
      info[word] += 1
for word in info:
  print(word, info[word])