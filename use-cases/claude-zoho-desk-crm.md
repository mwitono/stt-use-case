Use case · Zoho Desk · Zoho CRM · Claude AI

# Keluhan pelanggan selesai lebih cepat, tetap ditangani manusia

Claude AI membaca tiket di Zoho Desk, melengkapinya dengan riwayat akun dan deal dari Zoho CRM, lalu menyiapkan ringkasan dan draf balasan. Agen Anda yang memutuskan dan mengirim.  [Konsultasi gratis](#kontak)  [Ikuti satu keluhan](#alur)

Skenario solusi, bukan cerita klien. Nama dan situasi pada contoh bersifat fiktif. Cakupan akhir ditentukan setelah discovery.

## Masalah yang umum

- Agen membuka dua sistem untuk memahami satu keluhan
- Balasan ditulis dari nol atau dari templat umum
- Catatan ke CRM terlewat saat antrean padat
- Supervisor baru tahu ada masalah setelah SLA terlewat

## Pendekatan STT

- Zoho Desk tetap menjadi pusat tiket dan Zoho CRM sumber data pelanggan
- Claude AI menyiapkan ringkasan dan draf, agen yang menyetujui
- Dua pola integrasi: agen bertanya langsung, atau tiket baru memicu otomatisasi

STT sudah menjalankan Zoho Desk, integrasi chatbot, dan otomasi untuk klien asuransi. Lihat  [cerita Taspen Life](../stories/taspen-life.html) .

Satu keluhan, dari masuk sampai selesai

## Ikuti satu tiket di meja agen

Contoh: Bu Rina dari PT Maju Bersama (fiktif) menulis bahwa pesanan yang seharusnya tiba Senin belum ada kabar, dan bahannya untuk produksi minggu depan.Tiket masuk ke Zoho Desk, Claude AI menarik konteks dari Zoho CRM dan menyusun draf, agen menyetujui, lalu hasilnya dicatat kembali di CRM.

01

### Tiket terbentuk di Zoho Desk

Email atau pesan pelanggan menjadi tiket, masuk antrean dukungan dan memicu Claude AI.

02

### Claude AI menarik konteks dari Zoho CRM

Akun, kontak, deal yang berjalan, dan tiket sebelumnya dikumpulkan dalam satu ringkasan.

03

### Klasifikasi dan ringkasan

Claude AI mengusulkan kategori, sentimen, dan prioritas, misalnya karena pelanggan menyebut tenggat produksi dan punya deal aktif.

04

### Draf balasan dari data nyata

Draf mengakui masalah, menyebut status yang tercatat, dan menawarkan langkah berikutnya. Bagian yang butuh data tim lain diberi penanda.

05

### Agen meninjau dan mengirim

Agen membaca ringkasan, menyunting draf, lalu mengirim. Tidak ada pesan terkirim tanpa persetujuan agen.

06

### Hasil dicatat kembali di Zoho CRM

Catatan keluhan dan komitmen tindak lanjut tersimpan pada akun, sehingga tim sales melihatnya sebelum menghubungi pelanggan.

Skenario layanan

## Keluhan dan permintaan yang paling sering masuk

### Keluhan pengiriman atau layanan

Claude AI merangkum kronologi dari tiket dan catatan akun, menandai tenggat yang disebut pelanggan, dan menyusun draf permintaan maaf beserta langkah berikutnya.

### Permintaan penawaran

Claude AI mengenali peluang sales, menarik riwayat pembelian dan deal terbuka, lalu menyiapkan ringkasan untuk account manager.

### Pertanyaan produk dan cara pakai

Claude AI mencari artikel Knowledge Base yang relevan, menyusun jawaban singkat dengan rujukan, dan menandai artikel yang sudah usang.

### Eskalasi pelanggan penting

Claude AI menghitung status overdue dalam WIB, menyusun ringkasan satu paragraf untuk supervisor, dan merekomendasikan siapa yang menangani.

### Permintaan perubahan data

Claude AI mengekstrak perubahan yang diminta, membandingkannya dengan data di CRM, dan menyiapkan usulan update untuk disetujui agen.

### Laporan untuk supervisor

Claude AI membaca tiket terbuka, mengelompokkannya menurut tema keluhan, dan menunjukkan tiket yang melewati SLA beserta pelanggannya.

Arsitektur

## Dua cara menghubungkan Claude AI ke Zoho

Keduanya berjalan di sisi agen atau layanan Anda. Zoho Desk dan Zoho CRM tetap menjadi sumber data utama.Pola A dijalankan agen lewat Zoho MCP. Pola B dipicu webhook Zoho Desk ke layanan Anda. Keduanya berujung pada persetujuan agen.

A

### Pola A: agen bertanya, Claude AI menjawab

Agen CS memakai Claude AI yang terhubung ke Zoho lewat Zoho MCP dengan OAuth per pengguna. Cocok untuk ringkasan, riset pelanggan, dan laporan.

B

### Pola B: tiket baru memicu Claude AI

Webhook Zoho Desk memanggil layanan Anda, lalu Claude API, dan hasilnya ditulis balik sebagai komentar privat atau draf. Cocok untuk triase dan draf otomatis.

Soal lokasi data: Zoho tidak memiliki data center di Indonesia, dan Claude API memproses permintaan di luar negeri. Bila klien Anda terikat aturan residensi data, STT menyiapkan varian dengan CRM dan helpdesk di Indonesia serta masking data pribadi sebelum ke Claude AI. Cek aturan sektor Anda sebelum memilih.

Pengaman

## Claude AI menyiapkan, manusia memutuskan

### Persetujuan sebelum kirim

Draf tidak terkirim sebelum agen menyetujuinya. Penulisan ke CRM juga lewat persetujuan.

### Akses seperlunya

Akun layanan memakai scope minimum, dan data dibaca sesuai peran pengguna.

### Sumber terlihat

Setiap draf menyebut tiket, artikel KB, atau catatan CRM yang dipakai, sehingga agen bisa memeriksanya.

### Data pribadi dijaga

Nama, telepon, dan email dapat diganti token sebelum dikirim ke Claude AI, lalu dipulihkan di sisi Anda.

### Jejak audit

Pemanggilan model dan tindakan tulis dicatat. Paket Claude Enterprise menyediakan audit log dan kontrol retensi.

### Jalan keluar manual

Bila layanan AI tidak tersedia, tim tetap bekerja di Zoho Desk seperti biasa.

Tahapan implementasi

## Mulai kecil, ukur, lalu perluas

Durasi bersifat indikatif dan disesuaikan dengan volume tiket dan kanal Anda.

Fase 0 · 1–2 minggu

### Discovery

- Petakan alur tiket dan modul CRM
- Tentukan varian lokasi data
- Ukur kondisi awal layanan

Fase 1 · 2–4 minggu

### Proof of concept

- Ringkasan, klasifikasi, draf balasan
- Satu kanal dan satu tim kecil
- Audit log dan persetujuan agen

Fase 2 · 4–6 minggu

### Pilot

- Knowledge Base dan SOP
- Eskalasi dan laporan supervisor
- Pelatihan agen

Fase 3

### Produksi

- Kanal tambahan, termasuk WhatsApp
- Penulisan balik ke CRM
- SOP operasional dan peninjauan berkala

## Langkah pertama

Daftar kanal yang dipakai, 20 pertanyaan yang paling sering masuk, dan satu tim untuk uji coba.

## Ceritakan proses yang ingin Anda rapikan

Konsultasi awal gratis. Kami petakan sistem yang Anda pakai dan celah integrasinya.  [WhatsApp](https://wa.me/6287815055127)  [marketing@sttindo.com](mailto:marketing@sttindo.com)

PT Solusindo Total Teknikatama · Zoho Authorized Partner
The City Tower Level 12, Jl. MH Thamrin No. 81, Jakarta 10310 ·  [+62 21 294 91975](tel:+622129491975)  ·  [marketing@sttindo.com](mailto:marketing@sttindo.com)

[Tentang Kami](../about.html)  ·  [Kontak](../contact.html)  ·  [Kebijakan Privasi](../privacy.html)  ·  [Syarat Penggunaan](../terms.html)   [Chat WhatsApp](https://wa.me/6287815055127?text=Halo%2C%20saya%20tertarik%20dengan%20layanan%20Solusindo.%20Bisa%20bantu%20saya%3F)
