import sys
import math

lon = float(input().replace(",", ".")) # longitude utilisateur
lat = float(input().replace(",", ".")) # latitude utilisateur
n = int(input()) # nb défibrillateurs

temp = None
name = ""

for i in range(n):
    defib = input()

    lon_defib = float(defib.split(";")[4].replace(",", "."))
    lat_defib = float(defib.split(";")[5].replace(",", "."))

    d = math.sqrt(((lon_defib - lon) * math.cos(lat_defib + lat / 2)) ** 2 + (lat_defib - lat) ** 2) * 6371

    if temp is None or d < temp:
        temp = d
        name = defib.split(";")[1]

print(name)