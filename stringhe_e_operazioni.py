#esercizio1
testo = "Phyton"
print("Primo carattere:", testo[0])
print("Ultimo carattere:", testo[-1])
#esercizio2
testo = "CoMpUtEr"
print(testo.upper())
print(testo.lower())
#esercizio3
testo = "Programmazione"
lettera = "a"
conteggio = testo.count(lettera)
print(f"La lettera '{lettera}' compare {conteggio} volte.")
#esercizio4
testo = "Fantastico"
print(testo.startswith("F"))
print(testo.endswith("o"))
#esercizio5
testo = "corso"
print(testo[::-1])
#esercizio6
testo = "abcdefg"
print(testo[::-2])
#esercizio7
testo = "           ciao mondo      "
print(testo.strip())
#esercizio8
parola = "programmazione"
print(parola[:3]*3)