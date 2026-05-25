from datetime import datetime
import math
from abc import ABC, abstractmethod

class Kendaraan(ABC):
	def __init__(self, status):
		self.status = status
		self.__waktu_masuk = datetime.now()
		self.__tarif_per_jam = self._atur_tarif()
		
	@abstractmethod
	def _atur_tarif(self):
			pass
	
	def get_waktu_masuk(self):
		return self.__waktu_masuk

	def hitung_biaya(self):
		if self.status == "kantor":
			return 0

		durasi = datetime.now() - self.__waktu_masuk
		jam = max(1, math.ceil(durasi.total_seconds() / 3600))
		total = jam * self.__tarif_per_jam
		return int(total)


class Mobil(Kendaraan):
	def _atur_tarif(self):
		return 20000


class Motor(Kendaraan):
	def _atur_tarif(self):
		return 10000


class SistemParkir:
	def __init__(self):
		self.kapasitas_mobil = 15
		self.kapasitas_motor = 40

		self.data = {}
		self.counter = 1

	def hitung_jumlah(self, jenis):
		return sum(1 for k in self.data.values() if isinstance(k, jenis))

	def kendaraan_masuk(self):
		jenis = input("Jenis Kendaraan (mobil/motor): ").lower()
		status = input("Status (kantor/umum): ").lower()

		match status:
			case "kantor" | "umum":
				pass
			case _:
				print("Status Tidak Valid!")
				return

		match jenis:
			case "mobil":
				if self.hitung_jumlah(Mobil) >= self.kapasitas_mobil:
					print("Parkiran Mobil Penuh!")
					return
				kendaraan = Mobil(status)

			case "motor":
				if self.hitung_jumlah(Motor) >= self.kapasitas_motor:
					print("Parkiran Motor Penuh!")
					return
				kendaraan = Motor(status)

			case _:
				print("Jenis Kendaraan Tidak Valid!")
				return

		tiket = "T" + str(self.counter)
		self.counter += 1

		self.data[tiket] = kendaraan

		print("Tiket:", tiket)
		print("Waktu Masuk:", kendaraan.get_waktu_masuk())

	def kendaraan_keluar(self):
		tiket = input("Masukkan ID Tiket: ")

		if tiket not in self.data:
			print("Tiket Tidak Ditemukan!")
			return

		kendaraan = self.data.pop(tiket)
		biaya = kendaraan.hitung_biaya()

		print("Kendaraan Keluar")
		print("Tiket:", tiket)
		print("Biaya Parkir: Rp", biaya)

	def tampilkan_kendaraan(self):
		if not self.data:
			print("Parkiran Kosong")
			return

		print("Kendaraan Yang Sedang Parkir:")
		for tiket, kendaraan in self.data.items():
			jenis = "Mobil" if isinstance(kendaraan, Mobil) else "Motor"
			print("-", tiket, "|", jenis, "| Masuk:", kendaraan.get_waktu_masuk())

	def tampilkan_kapasitas(self):
		jumlah_mobil = self.hitung_jumlah(Mobil)
		jumlah_motor = self.hitung_jumlah(Motor)

		print("Kapasitas Parkir:")
		print(f"Mobil : {jumlah_mobil}/{self.kapasitas_mobil}")
		print(f"Motor : {jumlah_motor}/{self.kapasitas_motor}")