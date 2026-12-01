from pathlib import Path
import re

POLSKIE_ZNAKI = set("ąćęłńóśźż")

def wczytaj_slownik(sciezka_pliku):
  with open(sciezka_pliku, "r", encoding="utf-8") as plik:
    return {linia.strip().lower() for linia in plik if linia.strip()}


def czy_poprawne_slowo(slowo, polskie_slowa):
  male = slowo.lower()
  if not male:
    return False
  if any(znak in POLSKIE_ZNAKI for znak in male):
    return False
  return male in polskie_slowa


def znajdz_najdluzszy_fragment(tekst, polskie_slowa):
  wyrazy = re.findall(r"[0-9A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż]+", tekst)

  biezace_slowa = []
  biezaca_dlugosc = 0

  najlepsze_slowa = []
  najlepsza_dlugosc = 0

  for wyraz in wyrazy:
    if czy_poprawne_slowo(wyraz, polskie_slowa):
      biezace_slowa.append(wyraz)
      biezaca_dlugosc += len(wyraz)

      if biezaca_dlugosc > najlepsza_dlugosc:
        najlepsza_dlugosc = biezaca_dlugosc
        najlepsze_slowa = biezace_slowa.copy()
        print(
            f"Nowy rekord ({najlepsza_dlugosc} znaków):"
            f" {' '.join(najlepsze_slowa)}"
        )
    else:
      biezace_slowa = []
      biezaca_dlugosc = 0

  return " ".join(najlepsze_slowa), najlepsza_dlugosc


def main():
  baza = Path(__file__).resolve().parent
  polskie_slowa = wczytaj_slownik(baza / "popularne_slowa.txt")

  sciezka_ksiazki = baza / "lalka-tom-pierwszy.txt"
  tekst = sciezka_ksiazki.read_text(encoding="utf-8")

  fragment, dlugosc = znajdz_najdluzszy_fragment(tekst, polskie_slowa)
  print("\nNajdłuższy fragment:")
  print(fragment)
  print("Suma długości wyrazów:", dlugosc)


if __name__ == "__main__":
  main()