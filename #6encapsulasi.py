# encapsulasi
# membuat semua variabel private
# getter(mengambil variabel) setter(setting variable)

class Hero:
    
    def __init__(self,nama,health,attack):
        self.nama = nama
        self.health = health
        self.attack = attack

    # getter
    def getNama(self):
        return self.nama
    
    def getHealth(self):
        return self.health
    
    # setter
    def diserang(self,attackDmg):
        self.health -= attackDmg

hitam = Hero("putih",1000,400)
hitam.diserang(100)
print(hitam.getNama())
print(hitam.getHealth())
print(hitam.__dict__)