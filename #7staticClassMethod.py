# membuat semuanya menjadi private/tidak bisa diubah
class Hero:

    # private class variable
    __count = 0

    def __init__(object,nama):
        object.nama = nama
        Hero.__count += 1

    # for object
    def ambilCount1(object):
        return Hero.__count

    # for class but not object
    def ambilCount2():
        return Hero.__count

    # for class and object
    @staticmethod
    def ambilCount3():
        return Hero.__count
    
    @classmethod
    def ambilCount4(cls): #- cls di anggap class dan object
        return cls.__count


man = Hero("invisible")
woman = Hero("univisible")
print(man.__dict__)
print(man.ambilCount1())
print(Hero.ambilCount2())
print(Hero.ambilCount3())
print(Hero.ambilCount4())
print(man.__dict__)
