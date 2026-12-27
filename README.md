# STT Solusindo Use Case

Branch `main` diterbitkan ke Hostinger.

- `index.html`: beranda; kartu artikel ada di bagian Use Case, di bawah komentar `ARTIKEL` (terbaru di atas)
- `posts/YYYY-MM-DD-slug/index.html`: versi Indonesia
- `posts/YYYY-MM-DD-slug/en.html`: versi Inggris
- `blog/<slug>/index.html`: artikel blog (ID/EN dalam satu halaman, kelas `lang-id` / `lang-en`); daftar kartu di
  `blog/index.html`; gambar di `blog/img/`. Blog dipindahkan dari solusindotama.com/blog pada 19 Desember 2026.
  Artikel baru: tambahkan folder, tambahkan kartunya, lalu jalankan `python3 tools/agentize.py`.
- `.htaccess`: redirect dari URL blog lama berbasis tanggal ke URL slug
- `use-cases/`: skenario solusi
- `agent-data.json`: layanan, cerita sukses dan kontak untuk MCP dan WebMCP

Tampilan mengikuti solusindotama.com: semua halaman memakai `style.css` (tema gelap), tanpa CSS di dalam halaman.

Font use case dan blog mengikuti `blog/integrasi-shopee-tokopedia-zoho/`: Fraunces untuk judul, IBM Plex Mono untuk label
kecil, Inter untuk teks lainnya. Halaman baru memakai link Google Fonts yang sama dengan artikel itu, dan `<body class="post">`
(artikel) atau `<body class="editorial">` (halaman `use-cases/` dan beranda).

Artikel baru: tambahkan folder di `posts/` (wajib ada title dan meta description; salin susunan artikel yang sudah ada,
termasuk `<body class="post">`), tambahkan kartunya di bagian Use Case pada `index.html`, lalu jalankan
`python3 tools/agentize.py`. Skrip itu memperbarui sitemap, llms.txt, versi Markdown,
canonical dan JSON-LD.

Pindah domain: `SITE_URL=https://domain-baru/ python3 tools/agentize.py`.
