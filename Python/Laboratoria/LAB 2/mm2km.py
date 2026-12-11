mili = input("Enter number of milimeters [mm]: ")
mili = int(mili)

kilo_meters = mili // 1000000
mili_left = mili % 1000000

meters = mili_left //1000
mili_left = mili_left % 1000

centimeters = mili_left // 10
mili_left = mili_left % 10

print(kilo_meters, "km", meters, "m", centimeters, "cm", mili_left, "mm")
