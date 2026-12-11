res = []

with open("Laboratoria/LAB 7/Pliki/lotto.txt") as file:
    for line in file:
        numbers = line.split()[-1].split(",")
        res.extend(int(x) for x in numbers)

all_draws = len(res) // 6

for num in range(1, 50):
    percent = res.count(num) / all_draws * 100
    print(f"{num:<3} {percent:.2f}%")