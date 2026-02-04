# Buat filetxt1.txt ukuran ~100 KB
file_path = "filetxt1.txt"

# Isi dasar cerita
base_text = """Pada suatu senja yang tenang di tepi Danau Serayu, angin berhembus pelan membawa aroma dedaunan basah. 
Di pinggir danau itu, terdapat sebuah bangku kayu tua yang sudah menjadi saksi perjalanan waktu. Lira duduk di bangku itu, menatap air yang berkilauan, memikirkan penglihatannya tentang Ardan. 
Ia menarik napas panjang dan membiarkan bayangan masa depan itu menenangkan pikirannya. Semilir angin menyentuh pipinya, membawa aroma tanah basah yang menyegarkan. 
Permukaan danau berkilauan seperti cermin yang menampilkan bayangan masa depan. Lira menutup matanya sejenak, merasakan ketenangan dan kecemasan yang bercampur dalam hatinya. 
Bayangan Ardan muncul di permukaan air, berjalan dengan luka di bahu, tergesa-gesa menembus hutan gelap. Lira tahu ia harus menemukannya sebelum bahaya mendekat.
"""

# Hitung berapa kali pengulangan untuk mendekati 100 KB
repeat_count = 100 * 1024 // len(base_text.encode('utf-8'))

# Bangun konten final
full_text = base_text * repeat_count

# Simpan ke file
with open(file_path, "w", encoding="utf-8") as f:
    f.write(full_text)

print(f"File '{file_path}' berhasil dibuat dengan ukuran {len(full_text.encode('utf-8'))} bytes.")
