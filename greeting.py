perekonnanimi = input("Mis on teie perekonnanimi?")
sugu = input("Mis on teie sugu? (m või n):")


if sugu == "m":
  print("Tere, härra " + perekonnanimi + "!")
elif sugu == "n":
  print("Tere, prõua " + perekonnanimi + "!")
else:
  print("Tere tulemast, " + perekonnanimi + "! (sugu ei ole tähtis)." )
  