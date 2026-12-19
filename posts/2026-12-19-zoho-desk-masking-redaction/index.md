Untuk Direktur & Manajer IT · Trading & FMCG

# Data kartu dan rekening nasabah di tiket support: masking dan redaksi di Zoho Desk

Pelanggan sering mengirim nomor rekening, foto kartu atau data pribadi lewat tiket. Zoho Desk kini punya cara mengamankannya tanpa menghapus tiketnya. [Lihat solusinya](#solusi)

## Masalah: data sensitif tertinggal di riwayat tiket

Bayangkan distributor FMCG atau perusahaan trading dengan puluhan staf support. Pelanggan melaporkan transaksi yang salah dan menyertakan nomor rekening atau kartu di badan tiket. Staf penagihan memang perlu melihatnya, tetapi staf lain di departemen yang sama tidak. Jika data itu tetap terbaca di semua thread, risiko kebocoran ikut menempel selama tiket disimpan.

## Solusi: masking untuk menyembunyikan, redaksi untuk menghapus

Zoho mendokumentasikan dua mekanisme yang dipasang per departemen:

|  | Masking | Redaksi
| Tujuan | Membatasi siapa yang boleh melihat data yang masih dibutuhkan | Menghapus data yang tidak boleh disimpan lagi
| Data | Tetap tersimpan, tersembunyi di tiket dan respons API | Terhapus permanen
| Akses lanjutan | Pengguna berizin dapat membuka sementara; masking kembali saat tiket dimuat ulang | Tidak bisa dilihat atau dipulihkan

Tiket dan sisa riwayat percakapan tetap ada. Data yang di-mask juga tetap tersembunyi di balasan kutipan dan forward, sehingga tidak terkirim tidak sengaja. Semua tindakan (mask, lihat, unmask, redaksi) tercatat di audit log lengkap dengan pelaku dan waktunya.Ilustrasi tampilan tiket: kolom di-mask (terarsir) dan di-redaksi (hitam). Contoh buatan STT, bukan tangkapan layar Zoho dan bukan data klien.

## Alur kerja yang kami sarankanAlur proses untuk ilustrasi, bukan data klien. Dasar: skenario dalam dokumentasi Zoho.

## Langkah mulai

- Admin atau pengguna dengan izin Manage Privacy Settings membuka Setup > Security and Privacy > Masking and Redaction.
- Aktifkan Content Masking dan Content Redaction secara terpisah untuk departemen yang relevan, misalnya penagihan dan support pelanggan.
- Atur izin profil: siapa boleh mask, melihat, dan meredaksi.
- Tetapkan aturan internal kapan data di-mask dan kapan harus di-redaksi (misalnya setelah refund selesai).
- Tinjau audit log secara berkala.

## Keamanan data dan batasannya

Karena masking dan redaksi bersifat manual, kedisiplinan staf menjadi kunci. Masking juga hanya berlaku untuk kemunculan data pada thread atau komentar yang sama, bukan seluruh tiket. Untuk AI, catatan rilis Zoho juga memuat PII Protection yang menyamarkan data pribadi sebelum dikirim ke model GenAI dan agen AI; itu fitur terpisah dari masking manual ini.

## Sumber

-  [Zoho Desk release notes (Nov 2026)](https://www.zoho.com/desk/release-notes.html)
-  [Zoho Help: Understanding manual content masking and redaction in Zoho Desk](https://help.zoho.com/portal/en/kb/desk/data-administration/security-settings/articles/understanding-manual-content-masking-and-redaction-in-zoho-desk)

Fitur dan ketersediaan mengacu pada dokumentasi resmi Zoho per tanggal terbit dan dapat berubah. Cek edisi dan data center Anda sebelum implementasi. Zoho dan STT adalah entitas terpisah; tidak ada hasil klien STT yang diklaim di artikel ini.

## Pertanyaan yang sering diajukanApakah Zoho Desk mendeteksi data sensitif otomatis?

Tidak untuk fitur ini. Dokumentasi Zoho menyebut masking dan redaksi adalah tindakan manual; data sensitif tidak dideteksi otomatis.Edisi mana yang memilikinya?

Catatan rilis Zoho menandai fitur ini untuk edisi Professional ke atas, dan konfigurasinya dilakukan per departemen.Apakah data yang di-redaksi bisa dikembalikan?

Tidak. Redaksi menghapus data permanen dari Zoho Desk; ini berbeda dengan masking yang hanya menyembunyikan.Apakah ini menggantikan kepatuhan UU Pelindungan Data Pribadi?

Tidak. Ini alat bantu operasional. Kebijakan retensi dan dasar hukum pemrosesan data tetap harus ditetapkan perusahaan bersama penasihat hukum.

## Konsultasi gratis untuk tim support Anda

Ceritakan proses support Anda. Kami bantu memetakan bagian yang bisa dirapikan dengan Zoho Desk. [Jadwalkan konsultasi gratis](https://solusindotama.com/#contact)

marketing@sttindo.com

PT Solusindo Total Teknikatama · Zoho Authorized Partner
The City Tower Level 12, Jl. MH Thamrin No. 81, Jakarta 10310 ·  [+62 21 294 91975](tel:+622129491975)  ·  [marketing@sttindo.com](mailto:marketing@sttindo.com)

[Tentang Kami](../../about.html?lang=id)  ·  [Kontak](../../contact.html?lang=id)  ·  [Kebijakan Privasi](../../privacy.html?lang=id)  ·  [Syarat Penggunaan](../../terms.html?lang=id)  [Chat WhatsApp](https://wa.me/6287815055127?text=Halo%2C%20saya%20tertarik%20dengan%20layanan%20Solusindo.%20Bisa%20bantu%20saya%3F)
