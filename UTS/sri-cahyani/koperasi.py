from abc import ABC, abstractmethod

class TransaksiKoperasi(ABC):
    @abstractmethod
    def proses(self): pass

class Simpanan(TransaksiKoperasi):
    def __init__(self, saldo=0):
        self.__saldo = saldo
    def proses(self, setor=0, tarik=0):
        self.__saldo += setor - tarik
        print(f"Saldo Simpanan: Rp{self.__saldo}")

class Pinjaman(TransaksiKoperasi):
    def __init__(self, pokok, bunga_flat):
        self.__pokok = pokok
        self.__bunga = bunga_flat
    def proses(self):
        total = self.__pokok + (self.__pokok * self.__bunga)
        print(f"Total Pinjaman: Rp{total}")

if __name__ == "__main__":
    t1 = Simpanan(500000)
    t1.proses(setor=100000, tarik=50000)
    t2 = Pinjaman(1000000, 0.05)
    t2.proses()
