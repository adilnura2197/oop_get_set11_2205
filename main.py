class Oquvchi:
    def __init__(self, ism, yosh):
        self.ism = ism
        self.__yosh = yosh

    def get_yosh(self):
        return self.__yosh

    def set_yosh(self, yosh):
        if 7 <= yosh <= 18:
            self.__yosh = yosh
            print("Yosh yangilandi")
        else:
            print("Noto'g'ri yosh")


o1 = Oquvchi("Hasan", 15)
print(o1.get_yosh())
