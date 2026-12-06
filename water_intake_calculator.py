üks_klaas = 250

kasutaja_vastus = int(input("Mitu klaasi vett te täna olete joonud?"))

klaasivastused = üks_klaas * kasutaja_vastus

protsent = klaasivastused/2000*100

if protsent < 50:
  print("Joo rohkem vett, keha vajab seda!")
elif protsent < 100:
  print("Tubli, jätka samas vaimus!")
elif protsent >= 100:
  print("Suurepärane, oled oma päevase eesmärgi täitnud!")