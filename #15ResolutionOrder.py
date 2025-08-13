# urutan inheritance
class A:

    def show(self):
        print("show A")

class B:

    def show(self):
        print("show B")

class C(A,B):
    #   pass
    def show(self):
        print("show C")

Objects = C()
help(Objects)
print(Objects.show())