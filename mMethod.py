# magic method

class char():

    def __init__(self, nama, jumlah) -> None:
        self.nama = nama
        self.jumlah = jumlah
    
    # untuk debugging
    def __repr__(self):
        return "nama: {}, jumlah {}".format(self.nama, self.jumlah)
    
    # untuk program yg sudah jadi
    def __str__(self):
        return "nama: {}, jumlah {}".format(self.nama, self.jumlah)
    
    # untuk aritmatika
    def __add__(self, objek):
        return self.jumlah + objek.jumlah

    @property
    def __dict__(self):
        return "nama objek dan jumlah"

example = char("anonymous",1)
exampletry = char("admim",2)
print(repr(example))
print(exampletry)
print(example + exampletry)
print(example.__dict__)