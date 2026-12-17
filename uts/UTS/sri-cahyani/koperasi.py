from abc import ABC, abstractmethod

class TransaksiKoperasi(ABC):
    @abstractmethod
    def proses(self, jumlah: int) -> None: ...

class Simpanan(TransaksiKoperasi):
    def __init__(self, saldo: int = 0, mode: str = "setor") -> None:
        self.__saldo = max(0, saldo)
        self.mode = mode

    @property
    def saldo(self) -> int:
        return self.__saldo

    def proses(self, jumlah: int) -> None:
        if jumlah <= 0:
            return
        if self.mode == "setor":
            self.__saldo += jumlah
        elif self.mode == "tarik" and jumlah <= self.__saldo:
            self.__saldo -= jumlah

class Pinjaman(TransaksiKoperasi):
    def __init__(self, pokok: int, bulan: int) -> None:
        self.pokok = max(0, pokok)
        self.bulan = max(1, bulan)
        self.__saldo = self.pokok

    @property
    def saldo(self) -> int:
        return self.__saldo

    def proses(self, jumlah: int) -> None:
        bunga_flat_bulanan = self.pokok * (jumlah / 100)
        self.__saldo = self.pokok + (bunga_flat_bulanan * self.bulan)
