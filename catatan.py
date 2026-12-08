import os, json, sys, re
from datetime import datetime
from rich.panel import Panel
from rich.console import Console

main_folder = "/storage/emulated/0/proyekku/PROYEK_GABUT"
folder_penyimpanan = os.path.join(main_folder, "Catatan Penting")
os.makedirs(folder_penyimpanan, exist_ok=True)
file = os.path.join(folder_penyimpanan, "Note.json")
keyword = os.path.join(folder_penyimpanan, "Kata kunci.json")
console = Console()

class Helper:
	def simpan_semua(self, path, file):
		with open(path, "w", encoding="utf-8") as f:
			json.dump(file, f, indent=4, ensure_ascii=False)
	
	def buka_file(self, path, default):
		try:
			if os.path.exists(path):
				with open(path, "r") as f:
					return json.load(f)
			else:
				return default
		except:
			return default
			
	def sekarang(self):
		return datetime.now().strftime("%d/%m/%Y")
	
	def listed(self, teks):
		return re.findall(r"\w+|[^\w\s]", teks.lower())
					
class Operasi:
	def baca_catatan(self):
		prompt = input("\nApa yang ingin kamu ketahui? \n\n").strip()
		list_prompt = helper.listed(prompt)
		
	def pilah_catatan(self, teks):
		wordlist = teks.lower().replace(".","").replace(",","").split()
		kata_kunci = helper.buka_file(keyword, {})
		for kata in wordlist:
			kata_kunci[kata] = kata_kunci.get(kata, 0) + 1
		helper.simpan_semua(keyword, kata_kunci)
		
	def simpan(self, teks):
		now = helper.sekarang()
		file_catatan = helper.buka_file(file, [])
		sudah_ada = next((p for p in file_catatan if p["tanggal"].lower() == now.lower()), None)
		if sudah_ada:
			sudah_ada["catatan"] += teks
		else:
			file_catatan.append({
				"tanggal": now,
				"catatan": teks
			})
		self.pilah_catatan(teks)
		helper.simpan_semua(file, file_catatan)
		input("\nCatatan telah disimpan")
		utama.main_menu()
		
	def setup(self):
		catatan = []
		print("\nSilahkan tulis catatan Anda:")
		while True:
			wr = input()
			if wr.lower() == "done":
				break
			catatan.append(wr.strip())
		teks = "\n".join(catatan)
		konfirmasi = input("Catatan siap disimpan. Simpan sekarang?[Y/N] ").strip().lower()
		if konfirmasi in ["y", "yes", "ya"]:
			self.simpan(teks)
		else:
			utama.main_menu()
		
class Utama:
	def main_menu(self):
		while True:
			print()
			teks_panel = "1. Buat catatan.\n2. Baca catatan"
			console.print(Panel(teks_panel, title="Menu utama"))
			pilih = input("\nMasukan pilihan: ").strip()
			if pilih == "9":
				sys.exit()
			elif pilih == "1":
				ops.setup()
			elif pilih == "2":
				ops.baca_catatan()

helper = Helper()
utama = Utama()
ops = Operasi()

if __name__ == "__main__":
	utama.main_menu()
	