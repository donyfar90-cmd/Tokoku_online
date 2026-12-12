# Toko Online (versi baru dari KasirKu Cafe)

Arsitektur:

| Bagian | Fungsi | Lokasi |
|---|---|---|
| **Server toko** | Cloudflare Worker: API, penyimpanan (KV), menyajikan web admin dan web pelanggan | `worker.js` |
| **Admin** (dulu Kasir/Owner) | Web admin di `https://<worker>/admin`: pesanan, verifikasi bayar, resi, produk, pengaturan | `www_admin/index.html` |
| **Aplikasi Customer** | Web + APK Android (Capacitor), belanja, checkout, bayar e-wallet, lacak pesanan | `www_customer/index.html` |

Tidak ada lagi meja, QR meja, QRIS, pajak kafe, maupun server tablet/LAN.

## Pasang server (sekali saja)
1. `npm install`
2. Buat penyimpanan: `npx wrangler kv namespace create STORE` → salin `id` ke `wrangler.toml`.
3. Atur kata sandi admin (**wajib**, tanpa ini semua fitur admin ditolak):
   `npx wrangler secret put ADMIN_TOKEN` (pakai kata sandi panjang).
4. Deploy: `npm run deploy`
5. Buka `https://<nama-worker>.<akun>.workers.dev/admin`, masuk dengan token, lalu:
   - **Pengaturan Toko**: nama, WhatsApp, kurir & ongkir, aktifkan e-wallet (nomor + atas nama, QR opsional). Simpan.
   - **Produk**: tambah produk, foto, stok, varian.

Alternatif tanpa komputer: di GitHub tambahkan secrets `CLOUDFLARE_API_TOKEN` & `CLOUDFLARE_ACCOUNT_ID`, lalu jalankan workflow **Deploy Server Toko**.

## Aplikasi Customer (APK)
1. GitHub → Settings → Secrets and variables → Actions → **Variables** → buat `STORE_SERVER_URL` = alamat worker Anda.
2. Actions → **Build Aplikasi Customer (APK)** → unduh artifact `Toko-Online-Customer-APK`.
3. Pelanggan juga bisa langsung memakai web di `https://<worker>/` tanpa APK.

Jika `STORE_SERVER_URL` kosong, isi alamat server manual di Akun › Server toko.

## Alur pesanan
1. Pelanggan pilih produk → Checkout (data penerima, kurir, e-wallet) → server menghitung harga, ongkir, dan kode unik.
2. Pelanggan transfer ke nomor e-wallet toko sesuai nominal, unggah bukti (opsional), tekan **Saya Sudah Bayar**.
3. Admin cek mutasi e-wallet → **Konfirmasi Lunas** → **Kirim + Input Resi** → **Selesai**. Pelanggan melihat status & resi otomatis.
4. Pesanan belum dibayar otomatis batal setelah batas waktu (default 24 jam) dan stok dikembalikan.

## Catatan penting
- **Pembayaran e-wallet bersifat manual** (transfer ke nomor toko + verifikasi admin). Pembayaran otomatis (status lunas langsung) butuh payment gateway seperti Midtrans/Xendit/DOKU dengan akun merchant; bisa ditambahkan di endpoint `/api/order` dan webhook baru.
- Harga, ongkir, dan stok **dihitung ulang di server**; harga dari aplikasi tidak dipercaya.
- Ongkir memakai tarif flat per kurir yang Anda atur (belum cek tarif otomatis, mis. RajaOngkir).
- Stok memakai KV yang tidak atomik: bila dua orang membeli stok terakhir di detik yang sama, selisih 1 unit mungkin terjadi.
- Belum ada pembatasan laju (rate limit); untuk toko ramai aktifkan Cloudflare WAF/Rate Limiting.
- Gambar bukti bayar dapat dibuka siapa pun yang tahu ID pesanan acak 96-bit (tidak bisa ditebak).
