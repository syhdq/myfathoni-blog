# Arsip Tulisan M. Fathoni Yasin

Situs statis (Astro) berisi 18 tulisan dari https://myfathony.wordpress.com.

## Menjalankan

```bash
npm install
npm run dev      # http://localhost:4321
npm run build    # hasil di dist/
```

## Isi

- `src/content/posts/*.md`: satu file per tulisan. Isinya HTML bersih dari WordPress; boleh diedit langsung.
- `public/images/posts/`: 22 gambar lokal (9 di dalam tulisan + 13 gambar sampul).
  Dua sampul (`format-ideal-dakwah-kantor-1.jpg`, `leadership-training.jpg`) sudah dikecilkan dari ±5000px ke 1600px.
- `scripts/fetch_wordpress.py`: penarik sekali jalan. Tidak perlu dijalankan lagi. Kalau dijalankan ulang,
  file `.md` akan ditimpa (suntingan manual hilang) dan gambar yang sudah ada tidak diunduh ulang.

## Sebelum peluncuran

- [x] Teks sambutan di `src/pages/tentang.astro`.
- [x] Foto: `public/images/fathony.jpg`, dari ZS Academy (akademi.zakatsukses.org).
- [ ] Ganti `site` di `astro.config.mjs` dengan domain final (dipakai sitemap dan pratinjau WhatsApp).
- [ ] Tanyakan keluarga: ada tulisan lain di luar blog ini?

## Deploy (GitHub Pages)

Setiap push ke `main` dirakit dan diterbitkan otomatis oleh `.github/workflows/deploy.yml`. Domain diatur lewat `public/CNAME`.

1. GitHub → *Settings → Pages → Build and deployment → Source*: **GitHub Actions**.
2. DNS di Hostinger: empat record A `@` ke `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`; CNAME `www` ke `syhdq.github.io`.
3. Setelah sertifikat terbit, centang **Enforce HTTPS** di halaman yang sama.

Formulir Kenangan memakai [Web3Forms](https://web3forms.com): isi `WEB3FORMS_KEY` di `src/pages/kenangan.astro` dengan kunci akses yang dikirim ke email keluarga. Uji: kirim satu pesan dari `/kenangan/`, pastikan email masuk.

## Menampilkan pesan Kenangan

Kiriman tidak pernah tampil otomatis. Salin pesan yang dipilih ke `src/data/kenangan.json`, lalu commit (situs dirakit ulang otomatis):

```json
[
  { "nama": "Nama Pengirim", "hubungan": "rekan kerja", "pesan": "Isi pesan…" }
]
```

`hubungan` boleh dikosongkan (`""`).
