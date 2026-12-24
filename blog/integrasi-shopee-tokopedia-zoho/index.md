[Beranda](https://solusindotama.com)   [Blog](/blog/)   [Layanan](https://solusindotama.com/#services)   [Kontak](https://solusindotama.com/#contact)   [Konsultasi Gratis](https://solusindotama.com/#contact)

eCommerce25 Desember 2026

# Shopee dan Tokopedia ke Zoho: stok satu angka, pembukuan yang cocok

Cara menghubungkan pesanan, stok, dan dana marketplace ke Zoho Inventory dan Zoho Books.

## Masalahnya bukan hanya di stok

Tim admin membuka dua dashboard, menyalin pesanan, lalu memperbarui stok satu per satu. Di akhir bulan, tim keuangan menerima dana yang jumlahnya tidak sama dengan nilai penjualan karena sudah dipotong biaya marketplace dan pajak.

| Gejala | Akibat
| Stok diperbarui manual | Barang yang sama bisa terjual dua kali
| Pesanan diketik ulang | Salah SKU, jumlah, atau harga
| Dana cair dicatat sebagai penjualan | Omzet, biaya, dan pajak tercampur

## Apa yang tersedia di Zoho hari ini?

Zoho Inventory punya  [integrasi kanal penjualan bawaan](https://www.zoho.com/ca/inventory/help/integrations/sales-channel.html)  untuk kanal seperti Amazon, eBay, Etsy, dan Shopify. Pada dokumentasi yang kami periksa (25 Desember 2026), Shopee dan Tokopedia tidak tercantum. Keduanya dihubungkan lewat konektor pihak ketiga atau integrasi API.

Untuk Tokopedia, ada satu perubahan penting:  [Tokopedia Open API sudah dihentikan](https://partner.tiktokshop.com/docv2/page/vh1mgiuw)  dan integrasi dipindahkan ke TikTok Shop Partner Center, dengan batas migrasi 30 September 2025. Integrasi lama yang masih mengacu pada API Tokopedia perlu diperiksa. Shopee memakai  [Shopee Open Platform](https://open.shopee.com) , yang memerlukan pendaftaran aplikasi dan otorisasi per toko.

## Arsitektur yang kami sarankan

Zoho Inventory menjadi satu-satunya sumber angka stok. Zoho Books menerima transaksi keuangannya. Di depannya ada lapisan penghubung yang berbicara dengan tiap marketplace.Alur integrasi marketplace ke Zoho

### Tiga pilihan jalur

| Jalur | Cocok bila | Perlu diperhatikan
| Impor file dari Seller Center | Volume masih kecil, ingin mulai cepat | Stok tidak sinkron otomatis
| Konektor atau aplikasi omnichannel | Proses standar, ingin cepat jalan | Pastikan mendukung Shopee dan Tokopedia Indonesia, serta data dana cair
| Integrasi API khusus | Banyak SKU, bundling, multi-gudang, aturan sendiri | Perlu pemeliharaan saat API berubah

### Data apa bergerak ke mana

| Data | Arah | Di Zoho
| Produk dan SKU | Dipetakan sekali, lalu dijaga | Item di Inventory
| Pesanan baru dan batal | Marketplace ke Zoho | Sales Order
| Stok tersedia | Zoho ke marketplace | Stok per gudang
| Pengiriman dan resi | Dua arah, sesuai layanan kurir | Package dan Shipment
| Retur | Marketplace ke Zoho | Sales Return dan Credit Note
| Dana cair dan potongan | Marketplace ke Zoho | Pembayaran dan biaya di Books

## Pembukuan dana cair di Zoho Books

Catat penjualan sebesar nilai kotor, bukan sebesar uang yang masuk. Potongan dicatat sendiri, dan saldo di marketplace diperlakukan seperti rekening perantara sampai ditarik ke bank.Contoh ilustrasi satu pesanan tanpa PPN. Cek perlakuan akhirnya dengan konsultan pajak.

Soal PPh 22. Menurut  [siaran pers DJP](https://www.pajak.go.id/id/siaran-pers/pemungutan-pph-pasal-22-melalui-marketplace-mulai-dilaksanakan-1-oktober-2026) , sejak 1 Oktober 2026 marketplace yang ditunjuk, termasuk Shopee dan Tokopedia, memungut 0,5% dari omzet bruto (tidak termasuk PPN dan PPnBM). Pungutan itu bisa menjadi kredit pajak tahun berjalan atau bagian pelunasan PPh Final. Wajib Pajak orang pribadi beromzet sampai Rp500 juta setahun dikecualikan bila sudah menyampaikan surat pernyataan. Jadwal ini sempat berubah, lihat juga  [keterangan Dirjen Pajak di DDTCNews](https://news.ddtc.co.id/berita/nasional/1824132/djp-segera-ungkap-realisasi-pph-22-marketplace-akhir-november) .

## Hitung kapasitas API sebelum membangun

[API Zoho Inventory](https://www.zoho.com/inventory/api/v1/introduction/)  membatasi 100 permintaan per menit per organisasi. Batas hariannya mengikuti paket:

| Paket | Permintaan per hari
| Free | 1.000
| Standard | 2.000
| Professional | 5.000
| Premium / Enterprise | 10.000

Sebagai ilustrasi: jika satu pesanan memerlukan 4 panggilan API, paket Professional menampung sekitar 1.250 pesanan per hari, sebelum panggilan untuk sinkron stok. Periksa puncak hari kampanye, pakai antrean, dan kirim perubahan stok saja.

## Keamanan data

- Minta hanya izin API yang dipakai, dan simpan token di tempat terenkripsi, bukan di spreadsheet.
- Simpan data pembeli seperlunya. Ikuti aturan platform dan UU Pelindungan Data Pribadi.
- Catat setiap sinkronisasi agar selisih bisa ditelusuri.
- Batasi siapa yang boleh mengubah pemetaan SKU dan akun.

## Mulai dalam 4 langkah

- Rapikan SKU: satu kode per barang di Zoho dan di setiap toko, termasuk aturan bundling.
- Tentukan gudang sumber dan stok pengaman untuk marketplace.
- Uji satu toko dengan sedikit SKU. Cocokkan pesanan, stok, dan dana cair selama satu siklus pencairan.
- Tambah toko kedua, lalu aktifkan pembukuan otomatis setelah selisihnya bisa dijelaskan.

## Pertanyaan yang sering diajukanApakah stok bisa sinkron seketika?

Tergantung konektor, batas API, dan beban saat kampanye. Sisakan stok pengaman.Apakah cukup dengan Zoho Books saja?

Untuk pembukuan bisa. Untuk stok multi-gudang, pengiriman, dan kanal penjualan, Zoho Inventory lebih sesuai.Apakah tiap pesanan harus jadi invoice?

Tidak selalu. Ringkasan harian per toko bisa dipertimbangkan untuk volume besar, selama kebutuhan faktur pajak dan audit terpenuhi.Bagaimana dengan TikTok Shop?

Tokopedia dan TikTok Shop memakai Partner Center yang sama, jadi sebaiknya dirancang sekaligus.

## Ingin stok dan pembukuan marketplace rapi?

Konsultasi awal gratis. Kami petakan toko, SKU, volume pesanan, dan akun pembukuan Anda. [Jadwalkan konsultasi gratis](https://solusindotama.com/#contact)

marketing@sttindo.com

[

M](https://solusindotama.com/about/muljo-witono/)

[Muljo Witono](https://solusindotama.com/about/muljo-witono/)

CEO, PT Solusindo Total Teknikatama · 9 Tahun Implementasi Zoho · ZOHO Authorized Partner Indonesia

Muljo memimpin PT Solusindo Total Teknikatama, Zoho Authorized Partner yang berbasis di Jakarta. Dengan 9 tahun implementasi Zoho CRM, Books, Analytics, Desk, dan One untuk perusahaan Indonesia, ia mengkhususkan diri dalam transformasi digital end-to-end untuk perusahaan menengah.

[← Kembali ke Blog](/blog/)   [Beranda Solusindo →](https://solusindotama.com)

© 2026 PT Solusindo Total Teknikatama  [← Semua Artikel](/blog/)
