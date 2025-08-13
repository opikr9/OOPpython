class animals:

    def __init__(self,nama,jenis):
        self.nama = nama
        self.jenis = jenis

    def info(self):
        print("sh info animals")
        print("{} jenis: {}\n".format(
            self.nama,
            self.jenis,
            )
        )

class reptil(animals):
    def __init__(self,name):
        super().__init__(name,"reptil")

    def info(self):
        print("sh info animals ular")
        print("{} suara: sst jenis: {}".format(
            self.nama,
            self.jenis,
            )
        )

class unggas(animals):
    def __init__(self,name):
        super().__init__(name,"unggas")

# rakun = animals("rakun","melata")
ayam = unggas("ayam")
ular = reptil("ular")

ayam.info()
ular.info()