#SISTEM LAYANAN RESTORAN CEPAT SAJI
#MEMBUAT ALGORITMA

# 1. Mulai system
# 2. Pelanggan datang :
#   - jika VIP  -> masuk depan antrian
#   - jika biasa -> masuk belakang antrian
# 3. Jika pelanggan batal :
#   - simpan pesananan ke stack
#   - hapus dari antrian
# 4. Dapur :
#   - ambil pesananan dari depan antrian
#   - proses satu persatu
# 5. setelah selesai:
#   - tampilkan pesananan yang dilayani
# 6. selesai


#FLOW PROSES
 #start
# |
# |
# V
# pelanggan datang
# |
# V
# [VIP]
#  |--> Ya, -> masuk depan (deque)
#  |--> tidak -> masuk belakang (queue)
# [batalkan]
#  |-- ya, -> masuk stack + hapus dari antrian
#  |--> tidak

#  |
#  V
# dapur ambil dari depan
# |
# proses pesanan
# |
#ulangi sampai antrian kosong
# |
# END
