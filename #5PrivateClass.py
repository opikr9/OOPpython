class hero:
    jumlah = 0
    pass

    # class public bisa diubah bisa diakses
    def __init__(self,nama,attack,defend):
        self.nama = nama
        self.attack = attack
        self.defend = defend

    # class private tidak bisa diubah tidak bisa diakses
        self.__private = "private"

    # class protected
        self.__protected = "protected"
    

renner = hero("renner",900,1800)
print(renner.__dict__)
# renner.__private = "renner"
# print(renner.__private)
# print(renner.__dict__)
print(self.__private)
# print(self.__protected)
renner.__protected = "renner"
print(renner.__dict__)
print(renner.__protected)