class Identitas: #-> ini class
    # static/class variable nempel di class
    urutan = 0
    def __init__(self,nama,date):   # ini object
        # ini namanya class instance nempel di object
        self.name = nama
        self.tanggal = date
        Identitas.urutan += 1

        # print(f"Nama gw: {self.name} anak nomor: {self.number}")



Opik = Identitas("Opik Romadon",99.8)
print(f"Nama gw: {Opik.name} lahir: {Opik.tanggal}")
print(f"anak nomor: {Identitas.urutan}")
Cika = Identitas("Cika Nurfitri",39.14)
print(f"Nama gw: {Cika.name} lahir: {Cika.tanggal}")
print(f"anak nomor: {Identitas.urutan}")
Safira = Identitas("Safira Cantika Putri",155.24)
print(f"Nama gw: {Safira.name} lahir: {Safira.tanggal}")
print(f"anak nomor: {Identitas.urutan}")