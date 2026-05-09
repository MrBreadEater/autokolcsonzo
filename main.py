from abc import ABC, abstractmethod
from datetime import date


# ──────────────────────────────────────────────
# Absztrakt Auto osztály
# ──────────────────────────────────────────────
class Auto(ABC):
    def __init__(self, rendszam: str, tipus: str, berleti_dij: float):
        self.rendszam = rendszam
        self.tipus = tipus
        self.berleti_dij = berleti_dij

    @abstractmethod
    def __str__(self):
        pass


# ──────────────────────────────────────────────
# Személyautó
# ──────────────────────────────────────────────
class Szemelyauto(Auto):
    def __init__(self, rendszam: str, tipus: str, berleti_dij: float, utasok_szama: int):
        super().__init__(rendszam, tipus, berleti_dij)
        self.utasok_szama = utasok_szama

    def __str__(self):
        return (f"Személyautó | Rendszám: {self.rendszam} | Típus: {self.tipus} "
                f"| Díj: {self.berleti_dij} Ft/nap | Max. utasok: {self.utasok_szama}")


# ──────────────────────────────────────────────
# Teherautó
# ──────────────────────────────────────────────
class Teherauto(Auto):
    def __init__(self, rendszam: str, tipus: str, berleti_dij: float, teherbiras_tonna: float):
        super().__init__(rendszam, tipus, berleti_dij)
        self.teherbiras_tonna = teherbiras_tonna

    def __str__(self):
        return (f"Teherautó   | Rendszám: {self.rendszam} | Típus: {self.tipus} "
                f"| Díj: {self.berleti_dij} Ft/nap | Teherbírás: {self.teherbiras_tonna} t")


# ──────────────────────────────────────────────
# Bérlés
# ──────────────────────────────────────────────
class Berles:
    def __init__(self, auto: Auto, datum: date):
        self.auto = auto
        self.datum = datum

    def ar(self) -> float:
        return self.auto.berleti_dij

    def __str__(self):
        return (f"Bérlés | Rendszám: {self.auto.rendszam} | Típus: {self.auto.tipus} "
                f"| Dátum: {self.datum} | Ár: {self.ar()} Ft")


# ──────────────────────────────────────────────
# Autókölcsönző
# ──────────────────────────────────────────────
class Autokolcsonzo:
    def __init__(self, nev: str):
        self.nev = nev
        self.autok: list[Auto] = []
        self.berlesek: list[Berles] = []

    # ── Autó hozzáadása (belső) ──────────────
    def auto_hozzaadas(self, auto: Auto):
        self.autok.append(auto)

    # ── Autó bérlése ────────────────────────
    def auto_berlese(self, rendszam: str, datum: date):
        # Autó megkeresése
        auto = next((a for a in self.autok if a.rendszam == rendszam), None)
        if auto is None:
            raise ValueError(f"Nem létezik '{rendszam}' rendszámú autó.")

        # Dátum validáció
        if datum < date.today():
            raise ValueError("A bérlési dátum nem lehet múltbeli.")

        # Elérhetőség ellenőrzése
        foglalt = any(b.auto.rendszam == rendszam and b.datum == datum
                      for b in self.berlesek)
        if foglalt:
            raise ValueError(f"Az autó ({rendszam}) már foglalt ezen a napon ({datum}).")

        berles = Berles(auto, datum)
        self.berlesek.append(berles)
        return berles.ar()

    # ── Bérlés lemondása ─────────────────────
    def berles_lemondasa(self, rendszam: str, datum: date):
        berles = next(
            (b for b in self.berlesek
             if b.auto.rendszam == rendszam and b.datum == datum),
            None
        )
        if berles is None:
            raise ValueError(f"Nincs ilyen bérlés: {rendszam} – {datum}.")
        self.berlesek.remove(berles)
        return True

    # ── Bérlések listázása ───────────────────
    def berlesek_listazasa(self):
        return list(self.berlesek)

    # ── Autók listázása ──────────────────────
    def autok_listazasa(self):
        return list(self.autok)


# ──────────────────────────────────────────────
# Előkészítés (előre betöltött adatok)
# ──────────────────────────────────────────────
def elokeszit() -> Autokolcsonzo:
    kolcsonzo = Autokolcsonzo("Budapest Autókölcsönző")

    # 3 autó
    a1 = Szemelyauto("ABC-123", "Toyota Corolla", 12000, 5)
    a2 = Szemelyauto("DEF-456", "BMW 3-as", 22000, 5)
    a3 = Teherauto("GHI-789", "Mercedes Sprinter", 35000, 3.5)

    for a in (a1, a2, a3):
        kolcsonzo.auto_hozzaadas(a)

    # 4 bérlés (ma + jövőbeli dátumok)
    today = date.today()
    from datetime import timedelta

    adatok = [
        ("ABC-123", today + timedelta(days=1)),
        ("ABC-123", today + timedelta(days=3)),
        ("DEF-456", today + timedelta(days=2)),
        ("GHI-789", today + timedelta(days=1)),
    ]
    for rsz, d in adatok:
        kolcsonzo.berlesek.append(
            Berles(next(a for a in kolcsonzo.autok if a.rendszam == rsz), d)
        )

    return kolcsonzo


# ──────────────────────────────────────────────
# Felhasználói interfész
# ──────────────────────────────────────────────
def menu(kolcsonzo: Autokolcsonzo):
    print(f"\n{'═'*55}")
    print(f"  🚗  {kolcsonzo.nev}  🚗")
    print(f"{'═'*55}")

    while True:
        print("\n  1 – Autók megtekintése")
        print("  2 – Autó bérlése")
        print("  3 – Bérlés lemondása")
        print("  4 – Bérlések listázása")
        print("  0 – Kilépés")
        print(f"{'─'*55}")

        valasztas = input("  Választás: ").strip()

        # ── 1: Autók listája ──────────────────
        if valasztas == "1":
            autok = kolcsonzo.autok_listazasa()
            if not autok:
                print("\n  Nincs regisztrált autó.")
            else:
                print(f"\n  {'─'*51}")
                for a in autok:
                    print(f"  {a}")
                print(f"  {'─'*51}")

        # ── 2: Bérlés ────────────────────────
        elif valasztas == "2":
            print("\n  Elérhető autók:")
            for a in kolcsonzo.autok_listazasa():
                print(f"    • {a}")

            rendszam = input("\n  Rendszám: ").strip().upper()
            datum_str = input("  Dátum (ÉÉÉÉ-HH-NN): ").strip()
            try:
                datum = date.fromisoformat(datum_str)
                ar = kolcsonzo.auto_berlese(rendszam, datum)
                print(f"\n  ✅ Sikeres bérlés! Fizetendő: {ar:,.0f} Ft")
            except ValueError as e:
                print(f"\n  ❌ Hiba: {e}")

        # ── 3: Lemondás ──────────────────────
        elif valasztas == "3":
            berlesek = kolcsonzo.berlesek_listazasa()
            if not berlesek:
                print("\n  Nincs aktív bérlés.")
                continue
            print("\n  Aktív bérlések:")
            for i, b in enumerate(berlesek, 1):
                print(f"    {i}. {b}")

            rendszam = input("\n  Lemondandó rendszám: ").strip().upper()
            datum_str = input("  Dátum (ÉÉÉÉ-HH-NN): ").strip()
            try:
                datum = date.fromisoformat(datum_str)
                kolcsonzo.berles_lemondasa(rendszam, datum)
                print("  ✅ Bérlés sikeresen lemondva.")
            except ValueError as e:
                print(f"\n  ❌ Hiba: {e}")

        # ── 4: Bérlések listája ───────────────
        elif valasztas == "4":
            berlesek = kolcsonzo.berlesek_listazasa()
            if not berlesek:
                print("\n  Nincs aktív bérlés.")
            else:
                print(f"\n  {'─'*51}")
                for b in berlesek:
                    print(f"  {b}")
                print(f"  {'─'*51}")
                osszes = sum(b.ar() for b in berlesek)
                print(f"  Összes bevétel: {osszes:,.0f} Ft")

        # ── 0: Kilépés ────────────────────────
        elif valasztas == "0":
            print("\n  Viszlát! 👋\n")
            break

        else:
            print("\n  ⚠️  Érvénytelen választás, kérlek 0–4 közötti számot adj meg.")


# ──────────────────────────────────────────────
# Belépési pont
# ──────────────────────────────────────────────
if __name__ == "__main__":
    kolcsonzo = elokeszit()
    menu(kolcsonzo)
