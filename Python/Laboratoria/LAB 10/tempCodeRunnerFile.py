import random

def lotto() -> set[int]:

  lotto = set()
  while len(lotto) < 6:
      number = random.randint(1, 49)
      lotto.add(number)
  return sorted(lotto)

# ZADANIE 6

# Wrong_numbers = []
# Ryan = [1, 2, 3, 4, 5, 6]
# for i in range(0, 1000000):
#    if lotto() == Ryan:
#      print(F"Congratulations u have won")
#      break

# ZADANIE 7 - dla chetnych
attempt = 0
picked_numbers = [1, 2, 3, 4, 5, 6]
while lotto() != picked_numbers:
  attempt += 1 
else:
   print(F"Congratulations u have won at attempt nr {attempt}")