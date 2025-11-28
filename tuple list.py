# Nuri Zilvani
#D0425008

# Program TUPLE
#TUPLE tidak bisa diubah (immutable)

# Membuat tuple berisi beberapa data
warna = ("ungu", "biru", "hijau")

# Menampilkan seluruh tuple
print("Tuple warna:", warna)

# Mengakses item dalam tuple
print("Warna kedua:", warna[1])

# Mencari jumlah item tertentu dalam tuple
print("Jumlah 'ungu' di tuple:", warna.count("ungu"))

# Mendapatkan index suatu item
print("Index 'hijau':", warna.index("hijau"))

# warna[0] = "kuning"


#Program LIST
#LIST bisa diubah(mutable)

# Membuat list berisi beberapa data
buah = ["apel", "durian", "mangga"]

# Menampilkan seluruh list
print("List buah:", buah)

# Mengakses item dalam list
print("Buah pertama:", buah[0])

# Menambahkan item ke list
buah.append("pisang")
print("Setelah menambah pisang:", buah)

# Mengubah item pada list
buah[1] = "pepaya"
print("Setelah mengubah durian menjadi pepaya:", buah)

# Menghapus item dari list
buah.remove("mangga")
print("Setelah menghapus mangga:", buah)