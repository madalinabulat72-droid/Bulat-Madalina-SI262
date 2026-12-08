from dataclasses import dataclass, asdict
import json

#a1
#a2

CAI_SUSPECTE = ("\\Temp\\", "\\Roaming\\")


@dataclass
class Proces:
    pid: int
    nume: str
    user: str
    cale: str

    def e_suspect(self):
        return any(cale in self.cale for cale in CAI_SUSPECTE)


p = Proces(3120, "update.exe", "ana", r"C:\Users\ana\AppData\Local\Temp\update.exe")

print(p.pid, p.nume)
print(p)
print(p.e_suspect())

#a3
SUSPECTE_ID = {4625, 1102, 7045}


@dataclass
class Eveniment:
    id: int
    nivel: str
    sursa: str
    cont: str
    mesaj: str

    def e_suspect(self):
        return self.id in SUSPECTE_ID or self.nivel == "critical"

#a4
def procese_din_json(cale):
    with open(cale, encoding="utf-8") as f:
        return [Proces(**d) for d in json.load(f)]


procese = procese_din_json("start/procese.json")

print("procese:", len(procese))
print("suspecte:", sum(1 for p in procese if p.e_suspect()))

# B1
@dataclass
class Inventar:
    def suspecte(self):
        return [p for p in self.procese if p.e_suspect()]

    def pe_user(self):
        rezultat = {}
        for p in self.procese:
            rezultat.setdefault(p.user, []).append(p.nume)
        return rezultat
    procese: list

    @classmethod
    def din_json(cls, cale):
        with open(cale, encoding="utf-8") as f:
            return cls([Proces(**d) for d in json.load(f)])

    def __len__(self):
        return len(self.procese)


inv = Inventar.din_json("start/procese.json")
print("procese:", len(inv))

#B2
def suspecte(self):
        return [p for p in self.procese if p.e_suspect()]

def pe_user(self):
        utilizatori = {}

        for p in self.procese:
            utilizatori.setdefault(p.user, []).append(p.nume)

        return utilizatori
print("\nProcese suspecte:")
for p in inv.suspecte():
    print(f"[{p.pid}] {p.nume} {p.cale}")

print("\nProcese pe utilizatori:")
print(inv.pe_user())
def evenimente_din_json(cale):
    with open(cale, encoding="utf-8") as f:
        return [Eveniment(**d) for d in json.load(f)]

# B3 - Interfata CLI
def main():
    import argparse

    parser = argparse.ArgumentParser(description="Inventar procese Windows")
    parser.add_argument("capturi", help="Folderul cu fisierele JSON")
    parser.add_argument("--json", action="store_true", help="Afisare in format JSON")

    args = parser.parse_args()

    inv = Inventar.din_json(args.capturi + "/procese.json")
    ev = evenimente_din_json(args.capturi + "/evenimente.json")

    alarma = [e for e in ev if e.e_suspect()]

    if args.json:
        rezultat = {
            "procese_suspecte": [asdict(p) for p in inv.suspecte()],
            "evenimente_suspecte": [asdict(e) for e in alarma]
        }
        print(json.dumps(rezultat, indent=4, ensure_ascii=False))
    else:
        print(f"Procese: {len(inv)} | suspecte: {len(inv.suspecte())}")

        for p in inv.suspecte():
            print(f"[{p.pid}] {p.nume} - {p.cale}")

        print(f"Evenimente: {len(ev)} | alarma: {len(alarma)}")

        for e in alarma:
            print(f"{e.id} [{e.nivel}] {e.cont}: {e.mesaj}")


if __name__ == "__main__":
    main()

