# Toko Online

| Bagian | Fungsi | Alamat |
|---|---|---|
| **Server** | Cloudflare Worker + KV (`worker.js`, `wrangler.toml`) | `https://<worker>.workers.dev` |
| **Admin** | Pesanan, bayar e-wallet, resi, kasir langsung, produk, **semua pengaturan toko** (`www_owner/`) | web: `/admin` • APK: *Toko-Admin-APK* |
| **Aplikasi Customer** | Katalog, keranjang, checkout, bayar, lacak pesanan (`www_customer/`) | web: `/` • APK: *Toko-Customer-APK* |

## Semua pengaturan dari Admin (tab "Toko, Ongkir & E-Wallet")
Nama toko, **logo**, slogan, emoji, alamat, WhatsApp, Instagram, tentang toko, **warna utama**, teks promo, minimal belanja, buka/tutup toko,
gratis ongkir, e-wallet, layanan pengiriman, **menu bawah aplikasi** (sembunyikan/tampilkan, ganti nama & ikon, urutan, tambah *halaman info* atau *tautan*, maks. 5 tampil),
dan **urutan kategori produk**. Aplikasi pelanggan (web maupun APK) otomatis mengikuti dalam beberapa detik, tanpa build ulang. Nama, logo, dan warna juga dipakai saat "Tambahkan ke layar utama".

## Pasang
1. **KV**: `wrangler.toml` memakai binding `STORE` (kode juga mengenali nama lama `CAFE`).
2. **Rahasia admin**: Cloudflare → Workers & Pages → `toko-online` → Settings → Variables and Secrets → tambah **Secret** `ADMIN_TOKEN`.
3. **Deploy**: build otomatis dari GitHub menjalankan `npm run build` (menanam halaman ke `worker.js`) lalu `npx wrangler deploy`.
4. Buka `https://<worker>/admin`, masukkan `ADMIN_TOKEN`, atur toko & produk.
5. **APK** (opsional): GitHub → Settings → Secrets and variables → Actions → **Variables** → `STORE_SERVER_URL` = alamat worker, lalu jalankan workflow *Build Toko Online Customer APK* / *Admin APK*.

## Mengubah tampilan aplikasi
Edit `www_customer/index.html` atau `www_owner/index.html`, lalu commit. `npm run build` menanamnya ke `worker.js` saat deploy.

## Catatan
- Pembayaran e-wallet manual (transfer ke nomor toko + verifikasi admin).
- Harga & ongkir dihitung server. Nomor e-wallet baru tampil ke pembeli setelah pesanan dibuat.
- Halaman `/api/ping` menunjukkan status KV dan ADMIN_TOKEN untuk pengecekan masalah.
- Aktifkan Cloudflare Rate Limiting untuk `/api/order*` bila toko ramai.
