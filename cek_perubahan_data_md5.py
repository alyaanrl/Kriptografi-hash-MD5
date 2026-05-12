import hashlib

# Fungsi membuat hash MD5
def buat_md5(data):
    return hashlib.md5(data.encode()).hexdigest()

print("=== CEK PERUBAHAN DATA USER DENGAN MD5 ===")

# Input data awal
nama = input("Masukkan Nama : ")
email = input("Masukkan Email : ")
hp = input("Masukkan Nomor HP : ")

# Gabungkan data
data_awal = nama + email + hp

# Membuat hash awal
hash_awal = buat_md5(data_awal)

print("\n=== DATA AWAL ===")
print("Data :", data_awal)
print("Hash MD5 :", hash_awal)

# Input data baru
print("\nMasukkan Data Baru")

nama_baru = input("Masukkan Nama Baru : ")
email_baru = input("Masukkan Email Baru : ")
hp_baru = input("Masukkan Nomor HP Baru : ")

# Gabungkan data baru
data_baru = nama_baru + email_baru + hp_baru

# Membuat hash baru
hash_baru = buat_md5(data_baru)

print("\n=== DATA BARU ===")
print("Data :", data_baru)
print("Hash MD5 :", hash_baru)

# Membandingkan hash
print("\n=== HASIL PERBANDINGAN ===")

if hash_awal == hash_baru:
    print("Data Tidak Berubah")
else:
    print("Data Telah Berubah")