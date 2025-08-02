print ('-'*32)
print ("        selamat datang      ")
print ('-'*32)
    
operator_kasir = input ("nama kasir \t: ")
nama_pembeli = input ("nama pembeli \t: ")

daftar_barang = []

while True :
    nama_barang = input ("\nnama barang \t: ")
    harga_barang = int(input("harga barang \t: "))
    jumlah_beli = int(input("jumlah pembelian: "))

    daftar_barang.append ({
        "nama" : nama_pembeli,
        "barang" : nama_barang,
        "jumlah" : jumlah_beli,
        "total" : harga_barang * jumlah_beli
    })

    tambah = input ("\ntambah pembelian? (y/n) : ") 
    if tambah.lower() != 'y':
        break
totbel = sum (item['total'] for item in daftar_barang)

print ("\n--------struk pembelanjaan--------")
print (f"\nkasir \t\t : {operator_kasir}")
print (f"nama pembeli \t : {nama_pembeli}\n")
print ('-'*8, "daftar belanja", '-'*8)
for i, item in enumerate(daftar_barang, start=1) :
    print(f"\n{i}  {item['barang']}  {item['jumlah']}  {item['total']}")
print (f"\ntotal belanja \t : {totbel}")

pembayaran = int(input("jumlah pembayaran: "))
kembalian = pembayaran - totbel

print (f"pembayaran \t : {pembayaran}")
print (f"kembalian \t : {kembalian if kembalian >= 0 else 'pembayaran kurang'}")
print ("\nterima kasih sudah berbelanja")
print ('-'*32)