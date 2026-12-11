while True:
  file_name = input("Enter file name: ")
  try:
    with open(file_name) as file:
      count = 0
      for line in file:
        if line.strip() != "":
          count += 1
    print(count)
    break
  except FileNotFoundError:
    print("File not found. Try again.")