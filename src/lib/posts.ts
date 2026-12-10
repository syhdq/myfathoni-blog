import { getCollection } from 'astro:content';

export const getPosts = async () =>
  (await getCollection('posts')).sort((a, b) => b.data.date.valueOf() - a.data.date.valueOf());

export const isoDate = (d: Date) => d.toISOString().slice(0, 10);

// Tanggal tampil sebagai DD.MM.YYYY
export const dotDate = (d: Date) =>
  [d.getUTCDate(), d.getUTCMonth() + 1].map((n) => String(n).padStart(2, '0')).join('.') + '.' + d.getUTCFullYear();

export const CATEGORIES = ['Opini', 'Renungan', 'Catatan'] as const;

export const categoryUrl = (c: string) => `/kategori/${c.toLowerCase()}/`;

// Pilihan keluarga, tampil paling atas di beranda (urutan sesuai keinginan keluarga).
export const FEATURED = ['kematian-terindah', 'bergeraklah', 'a-m-a-l'];

// Seri yang diterbitkan berurutan pada 4 Februari 2019; urutan baca = urutan terbit.
export const SERIES = {
  name: 'Seri Dakwah Kantor',
  anchor: 'seri-dakwah-kantor',
  ids: [
    'urgensi-dakwah-perkantoran',
    'big-picture-dawah-kantor-sebuah-grand-strategy',
    'mencari-format-ideal-model-dakwah-kantor',
    'membentuk-karakter-utama-muslim-perkantoran',
    '7-profil-account-dakwah-perusahaan-kapasitas-internal',
    '7-profile-account-dakwah-perusahaan-kapasitas-eksternal',
    'bagaimana-mewujudkan-profil-ideal-para-pelaku-dakwah-kantor',
    'ifgd-program-pembentukan-karakter',
    'membidik-keluarga-kantoran-yang-bahagia-dan-harmonis',
    'pendidikan-anak-di-era-layar',
    'zakat-sebagai-media-kontrol-terhadap-pola-hidup-kapitalisme',
  ],
};
