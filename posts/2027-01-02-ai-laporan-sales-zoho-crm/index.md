Skenario solusi · AI & Zoho CRM

# Laporan sales di Zoho CRM, cukup dengan bercerita

Sales menceritakan hasil kunjungannya satu kali. AI mengisi formulir di Zoho CRM, lalu sales memeriksa dan menyetujui. Contohnya sebuah perusahaan jasa pertambangan di Indonesia. [Lihat alurnya](#solusi)

## Mengapa laporan kunjungan sering terlambat?

Sales di jasa pertambangan bisa menghabiskan hari di jalan hauling dan workshop customer. Setelah itu ia masih harus membuka CRM dan mengetik hal yang sama di beberapa tempat: laporan meeting, kebutuhan produk, lalu tugas untuk departemen lain. Biasanya pekerjaan ini ditunda sampai malam, atau sampai akhir minggu.

### Untuk tim sales

- Satu kunjungan diketik berulang di beberapa formulir
- Detail kecil terlupa saat laporan dibuat belakangan
- Waktu untuk customer terpakai untuk administrasi

### Untuk manajer & departemen lain

- Posisi deal harus ditanyakan lewat chat
- Tim teknik menerima permintaan yang tidak lengkap
- Tidak jelas siapa mengerjakan apa, dan kapan

## Idenya: satu cerita, beberapa catatan

Sales tidak perlu menghafal urutan kolom. Ia bercerita dengan bahasa sehari-hari, dan AI memilah isinya ke kolom yang tepat di Zoho CRM. Keputusan tetap di tangan sales: tidak ada tugas yang dikirim sebelum ia setuju.Alur yang diusulkan, dari kunjungan sampai tugas diterima PIC.

## Alurnya dalam 4 langkah

Ini rancangan solusi, bukan laporan hasil klien. Nama, tanggal, dan percakapan di bawah ini fiktif.

### 1. Setelah kunjungan: sales bercerita

Di tempat yang aman, sales menekan mikrofon di keyboard ponselnya dan berbicara. Suara langsung menjadi teks, lalu ditempel di formulir kunjungan Zoho CRM.Ilustrasi kunjungan sales ke area tambang, dibuat dengan AI.

### Contoh cerita sales

“Hari ini ke PT Contoh Tambang, ketemu Pak Rudi, kepala maintenance. Mereka tambah tiga excavator kelas 50 ton, mulai kerja 15 Februari. Minta bucket batuan untuk tiga unit, sekalian paket servis berkala. Ada keluhan juga, selang hidrolik EX‑12 bocor. Saya janji survei tanggal 21, penawaran tanggal 22.”

### 2. AI mengisi formulir

Zoho CRM mengirim cerita itu ke AI lewat layanan penghubung (middleware). Hasilnya kembali sebagai draf yang sudah terisi.

| Kolom di Zoho CRM | Isi dari cerita
| Customer dan kontak | PT Contoh Tambang, Pak Rudi (kepala maintenance)
| Ringkasan | Customer menambah tiga excavator kelas 50 ton, mulai kerja 15 Februari
| Kebutuhan 1 | Bucket batuan, 3 unit
| Kebutuhan 2 | Paket servis berkala untuk 3 unit
| Keluhan | Selang hidrolik unit EX‑12 bocor
| Tindak lanjut | Survei 21 Januari, penawaran 22 Januari
| Perlu dilengkapi | Tipe excavator dan jumlah jam kerja per bulan belum disebut

Baris terakhir penting. Jika sesuatu tidak disebut, AI diminta menandainya sebagai pertanyaan, bukan menebak.

### 3. Sales memeriksa dan menyetujui

Sales membaca draf, memperbaiki yang keliru, dan melengkapi yang kosong. Setelah ia menyetujui, barulah data dipakai untuk pekerjaan berikutnya.

### 4. Tugas sampai ke orang yang tepat

Satu kebutuhan produk bisa melibatkan beberapa departemen. AI mengusulkan pekerjaannya, sedangkan PIC diambil dari daftar yang ditentukan perusahaan.

| Bagian | Pekerjaan | PIC | Tenggat
| Teknik | Survei tiga unit excavator | Supervisor Teknik | 21 Januari
| Teknik | Periksa selang hidrolik EX‑12 | Supervisor Teknik | Sesuai SLA
| Produk | Cocokkan ukuran bucket dengan tipe unit | Staf Produk | Setelah survei
| Pembelian | Cek stok, harga, dan waktu kirim | Staf Pembelian | Setelah produk cocok
| Sales | Kirim penawaran | Sales | 22 Januari

## Setelah beberapa kunjungan: ringkasan deal

Kebutuhan customer tambang sering berubah. Tiga unit menjadi dua, jadwal mundur, lalu ada permintaan tambahan. AI dapat membaca semua catatan kunjungan pada satu deal dan menyusun ringkasan: posisi terakhir, apa yang berubah, dan apa yang belum dijawab. Manajer membuka satu halaman tanpa membaca catatan satu per satu.

## Apa yang berubah bagi sales

| Pekerjaan | Tanpa AI | Dengan AI
| Mengisi laporan | Mengetik kolom satu per satu | Bercerita, lalu memeriksa draf
| Kebutuhan produk | Ditulis ulang di formulir lain | Dibuat dari cerita yang sama
| Tugas departemen lain | Dikirim lewat chat | Dibuat di Zoho CRM setelah disetujui
| Informasi yang kurang | Baru ketahuan saat membuat penawaran | Ditandai di draf
| Riwayat deal | Dibaca dari awal | Diringkas dari semua kunjungan

## Yang didapat setiap tim

Satu cerita yang sudah disetujui dipakai bersama. Setelah solusi berjalan, setiap tim mendapat bagian yang mereka perlukan. Tim lain di sini adalah Teknik, Produk, dan Pembelian.Manfaat yang dituju rancangan ini, bukan hasil pengukuran di klien.

## Kendali dan keamanan data

- Manusia menyetujui. AI hanya membuat draf dan bisa salah memahami cerita, terutama angka dan nama.
- Data yang perlu saja. Nama customer dan kontak bisa diganti kode sebelum dikirim ke AI. Penyaringan otomatis bisa terlewat, jadi sales sebaiknya tidak menyebut harga dan nomor telepon.
- Catatan tetap di Zoho CRM. Layanan penghubung dirancang tidak menyimpan berkas atau isi cerita.
- Penyedia AI. Anthropic menyatakan data API yang disimpan tidak dipakai melatih model tanpa izin. Masa simpan bergantung pada model dan perjanjian, jadi periksa sebelum mulai.
- Data pribadi. Tentukan dasar pemrosesan dan beri tahu pihak terkait sesuai UU PDP.

## Zia bawaan atau AI lewat middleware?

Zoho CRM sudah memiliki asisten AI bernama Zia. Zia dapat mencatat dan memperbarui data lewat suara, serta meringkas percakapan. Untuk tim yang hanya perlu catatan dan ringkasan, mulailah dari sana.

Middleware dengan model seperti Claude layak dipertimbangkan bila satu cerita harus dipecah menjadi beberapa record yang saling terhubung, mengikuti formulir dan aturan PIC perusahaan Anda sendiri. Konsekuensinya ada biaya pembuatan, biaya operasional, dan pemakaian AI. Kami menyarankan uji keduanya dengan cerita yang sama.

## Apa yang perlu diukur

Kami tidak menjanjikan angka penghematan. Catat lima hal ini sebelum uji coba, lalu bandingkan:

- Waktu yang dipakai sales untuk satu laporan
- Persentase kunjungan yang tercatat pada hari yang sama
- Jumlah kolom yang harus diperbaiki sales pada draf AI
- Jumlah permintaan yang dikembalikan karena tidak lengkap
- Jarak waktu dari kunjungan sampai penawaran dikirim

## Yang perlu disiapkan

- Formulir kunjungan yang disepakati: kolom mana yang wajib dan mana yang boleh menyusul
- Daftar jenis pekerjaan, PIC, dan batas waktu per departemen
- Edisi Zoho CRM yang sesuai. Jumlah workflow, webhook, dan panggilan API berbeda di tiap edisi
- Sinyal internet saat mengirim cerita. Di area tanpa sinyal, teks disimpan dulu di ponsel
- Aturan penggunaan ponsel di area tambang. Bercerita dilakukan di tempat yang diizinkan

Fitur diperiksa pada 2 Januari 2027 dan dapat berubah. Sumber:  [workflow rules Zoho CRM](https://help.zoho.com/portal/en/kb/crm/automate-business-processes/workflows/articles/configuring-workflow-rules) ,  [webhook Zoho CRM](https://help.zoho.com/portal/en/kb/crm/automate-business-processes/actions/articles/webhooks-workflow) ,  [Zia](https://www.zoho.com/crm/sales-assistant.html) ,  [ringkasan percakapan Zia](https://help.zoho.com/portal/en/kb/crm/zia-artificial-intelligence/generative-ai/articles/zia-models) ,  [retensi data API Anthropic](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention) .

## Mulai dalam 4 langkah

- Kumpulkan 10 sampai 20 contoh cerita kunjungan, lalu samarkan datanya.
- Sepakati formulir, daftar PIC, dan tenggat bersama kepala departemen.
- Uji coba dengan dua atau tiga sales selama beberapa minggu. Semua draf diperiksa.
- Bandingkan lima ukuran di atas, perbaiki, lalu perluas ke tim lain.

## Pertanyaan yang sering diajukanApakah sales harus belajar membuat prompt?

Tidak. Sales bercerita seperti biasa. Instruksi untuk AI disiapkan di belakang layar. Cukup biasakan menyebut lima hal: siapa yang ditemui, kebutuhannya, jumlah dan tanggal, keluhan, serta langkah berikutnya.Bagaimana kalau AI salah?

Karena itu ada langkah pemeriksaan. Cerita asli tetap tersimpan di formulir, sehingga sales dapat membandingkannya dengan draf.Apakah bisa tetap berjalan tanpa AI?

Bisa. Formulir, action plan, dan dashboard di Zoho CRM tetap dapat diisi manual. AI ditambahkan untuk mengurangi pengetikan.Apakah hanya untuk pertambangan?

Tidak. Pola yang sama cocok untuk tim lapangan lain yang satu kunjungannya melibatkan banyak departemen. Lihat juga  [Zoho CRM untuk tim sales](../2026-12-04-zoho-crm-tim-sales/index.html)  dan  [Claude AI untuk Zoho CRM dan Zoho Desk](../../use-cases/claude-zoho-desk-crm.html) .

## Ingin mencoba dengan cerita sales Anda sendiri?

Konsultasi awal gratis. STT (Solusindo Total Teknikatama) memetakan formulir dan alur kunjungan Anda, lalu menilai apakah Zia cukup atau perlu middleware. [Jadwalkan konsultasi gratis](https://solusindotama.com/#contact)

marketing@sttindo.com

PT Solusindo Total Teknikatama · Zoho Authorized Partner
The City Tower Level 12, Jl. MH Thamrin No. 81, Jakarta 10310 ·  [+62 21 294 91975](tel:+622129491975)  ·  [marketing@sttindo.com](mailto:marketing@sttindo.com)

[Tentang Kami](../../about.html?lang=id)  ·  [Kontak](../../contact.html?lang=id)  ·  [Kebijakan Privasi](../../privacy.html?lang=id)  ·  [Syarat Penggunaan](../../terms.html?lang=id)  [Chat WhatsApp](https://wa.me/6287815055127?text=Halo%2C%20saya%20tertarik%20dengan%20layanan%20Solusindo.%20Bisa%20bantu%20saya%3F)
