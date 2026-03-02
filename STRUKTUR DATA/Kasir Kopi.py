
# Membuat Tuple Menu tetap (Nama Kopi, Harga)
MENU_KOPI = (
    ("Americano", 15000),
    ("Caffe Latte", 22000),
    ("Caramel Macchiato", 28000),
    ("Kelepon", 18000)
)

def kasir_kopi():
    #Membuat List Keranjang belanja pelanggan
    keranjang_belanja = []
    total_harga = 0

    print("☕ Selamat Datang di Kedai Kopi! ☕")
    print("------------------------------------------")
    
    # Menampilkan menu dari Tuple
    for i, item in enumerate(MENU_KOPI, 1):
        print(f"{i}. {item[0]} - Rp {item[1]}")
    
    print("\n--- Simulasi Pemesanan ---")
    
    # Menambah pesanan ke dalam LIST
    pesanan_1 = MENU_KOPI[0] # Memilih amiricano
    keranjang_belanja.append(pesanan_1)
    print(f" Menambahkan {pesanan_1[0]} ke keranjang.")
    
    pesanan_2 = MENU_KOPI[3] # Memilih kelepon
    keranjang_belanja.append(pesanan_2)
    print(f"Menambahkan {pesanan_2[0]} ke keranjang.")

    pesanan_3 = MENU_KOPI[1]
    keranjang_belanja.append (pesanan_3)
    print(f"Menambahkan {pesanan_3[0]} ke keranjang.")

    # Menghitung total dari List
    print("\n--- Pesanan ---")
    for kopi, harga in keranjang_belanja:
        print(f" {kopi}: Rp {harga}")
        total_harga += harga
    
    print(f"\n Total yang harus dibayar: Rp {total_harga}")
    print("Terima kasih, pesanan Anda sedang diproses!")

kasir_kopi()