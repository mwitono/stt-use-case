# STT Solusindo Use Case

Branch `main` diterbitkan ke Hostinger.

- `index.html`: beranda; kartu artikel ada di bagian Use Case, di bawah komentar `ARTIKEL` (terbaru di atas)
- `posts/YYYY-MM-DD-slug/index.html`: versi Indonesia
- `posts/YYYY-MM-DD-slug/en.html`: versi Inggris
- `stories/`, `use-cases/`: cerita sukses dan skenario solusi
- `agent-data.json`: layanan, cerita sukses dan kontak untuk MCP dan WebMCP

Tampilan mengikuti solusindotama.com: semua halaman memakai `style.css` (tema gelap, font Inter), tanpa CSS di dalam
halaman.

Artikel baru: tambahkan folder di `posts/` (wajib ada title dan meta description; salin susunan artikel yang sudah ada,
termasuk `<body class="post">`), tambahkan kartunya di bagian Use Case pada `index.html`, lalu jalankan
`python3 tools/agentize.py`. Skrip itu memperbarui sitemap, llms.txt, versi Markdown,
canonical dan JSON-LD.

Pindah domain: `SITE_URL=https://domain-baru/ python3 tools/agentize.py`.
