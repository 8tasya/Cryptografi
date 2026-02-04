# generate_1mb_txt.py
filename = "filetxt2.txt"
target_size_kb = 1024  # 1 MB = 1024 KB
target_size_bytes = target_size_kb * 1024

# Contoh teks yang akan diulang
text = (
    "Pada suatu senja yang tenang di tepi Danau Serayu, angin berhembus pelan membawa aroma dedaunan basah. "
    "Di pinggir danau itu, terdapat sebuah bangku kayu tua yang sudah menjadi saksi perjalanan waktu. "
    "Di sanalah seorang gadis bernama Lira sering duduk sambil menatap air yang berkilauan. "
)

# Hitung berapa kali teks harus diulang agar mendekati 1 MB
repeat_count = target_size_bytes // len(text.encode('utf-8')) + 1

with open(filename, "w", encoding="utf-8") as f:
    f.write(text * repeat_count)

print(f"File '{filename}' berhasil dibuat dengan ukuran sekitar 1 MB.")
