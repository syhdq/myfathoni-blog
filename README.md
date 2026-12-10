# Arsip Tulisan M. Fathony Yasin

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

- [ ] Teks sambutan di `src/pages/tentang.astro` (masih placeholder, ditandai `TODO`).
- [x] Foto: `public/images/fathony.jpg`, dari ZS Academy (akademi.zakatsukses.org).
- [ ] Ganti `site` di `astro.config.mjs` dengan domain final (dipakai sitemap dan pratinjau WhatsApp).
- [ ] Tanyakan keluarga: ada tulisan lain di luar blog ini?

## Deploy (Netlify)

1. Push repo ke GitHub, lalu di Netlify: *Add new site → Import from Git*. Build command `npm run build`, publish dir `dist`.
2. Di *Site configuration → Forms*, aktifkan **form detection**, lalu deploy ulang.
3. Di *Forms → Form notifications*, tambahkan notifikasi email ke pemilik.
4. Uji: kirim satu pesan dari `/kenangan/`, pastikan email masuk.

## Menampilkan pesan Kenangan

Kiriman tidak pernah tampil otomatis. Salin pesan yang dipilih ke `src/data/kenangan.json`, lalu commit (Netlify build ulang otomatis):

```json
[
  { "nama": "Nama Pengirim", "hubungan": "rekan kerja", "pesan": "Isi pesan…" }
]
```

`hubungan` boleh dikosongkan (`""`).
