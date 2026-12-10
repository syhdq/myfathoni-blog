// Sekali jalan: buat versi duotone foto beliau untuk beranda gelap.
// node scripts/duotone.mjs [bayangan] [terang] [keluaran]
import sharp from 'sharp';

const [, , dark = '0a0a09', light = 'b4552d', out = 'public/images/fathony-duotone.jpg'] = process.argv;
const rgb = (hex) => [0, 2, 4].map((i) => parseInt(hex.slice(i, i + 2), 16));
const [d, l] = [rgb(dark), rgb(light)];

const { data, info } = await sharp('public/images/fathony.jpg')
  .greyscale()
  .normalise()
  .raw()
  .toBuffer({ resolveWithObject: true });
const px = Buffer.alloc(info.width * info.height * 3);
for (let i = 0; i < data.length; i++) {
  const t = data[i] / 255;
  for (let c = 0; c < 3; c++) px[i * 3 + c] = Math.round(d[c] + (l[c] - d[c]) * t);
}
await sharp(px, { raw: { width: info.width, height: info.height, channels: 3 } })
  .jpeg({ quality: 82, mozjpeg: true })
  .toFile(out);
console.log('ditulis', out);
