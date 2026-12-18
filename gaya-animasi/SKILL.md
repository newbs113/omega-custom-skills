# Gaya Animasi — 10 Gaya Animasi Satu File HTML

Gunakan skill ini saat Joe minta animasi, video animasi pendek, atau menyebut
salah satu dari 10 gaya di bawah. Sumber awal: dokumen "10 Gaya Animasi
Claude · Prompt Lengkap" dari @haizyyyy_ yang dikirim Joe pada 2026-12-15
(https://docs.google.com/document/d/1b05wzuIfErN0U2RKMhH5ZH5VPJFFB0HdUV9B6oHB9p0/mobilebasic).
Teknik di bawah ditulis ulang sebagai panduan kerja Omega, bukan salinan
prompt aslinya.

## Format dasar semua gaya

- SATU file HTML yang langsung jalan: HTML + CSS + JavaScript murni,
  SVG atau `<canvas>`, tanpa library luar — kecuali Low poly 3D yang memakai
  three.js dari CDN.
- Rasio 9:16 (vertikal, cocok Shorts/Reels), tampil di tengah layar,
  loop mulus 6 detik (Low poly 8 detik) kecuali Joe minta durasi lain.
- Adegan bawaan contoh dokumen: balon udara merah-putih melayang di atas
  dua lapis bukit hijau, penumpang kecil melambai, matahari kiri atas,
  tiga awan bergeser, burung kecil, pohon di bukit. Adegan boleh diganti
  total sesuai permintaan Joe (mis. hewan purba untuk channel anak);
  bagian gaya/teknik dipertahankan.
- Karakter harus hidup dan bergerak (aturan Joe): gerakan naik-turun,
  melambai, mengepak, bergoyang — bukan gambar diam yang digeser.
- Loop tidak boleh terasa melompat: posisi akhir = posisi awal.
- Serahkan sebagai file HTML yang bisa dibuka Joe; bila Joe minta video,
  render/rekam animasinya jadi MP4 vertikal.

## 10 gaya dan teknik kuncinya

### 01 · Pixel art 16-bit
- Gambar adegan di kanvas kecil 108×192 piksel, perbesar dengan
  `image-rendering: pixelated` tanpa anti-aliasing.
- Palet terbatas ±14 warna. Gradasi langit memakai dithering Bayer 2×2,
  bukan gradasi halus.
- Garis tepi gelap 1 piksel, sisi kanan benda lebih gelap agar membulat.
- Gerakan patah-patah 8 fps, semua posisi dibulatkan ke grid piksel.

### 02 · Claymation (stop-motion plastisin)
- Benda tebal membulat, warna pastel jenuh.
- Volume lewat filter SVG: feGaussianBlur → feDiffuseLighting +
  feSpecularLighting (cahaya kiri atas) untuk tepi membulat dan kilap lembut.
- Tekstur sidik jari: feTurbulence halus + feDisplacementMap kecil;
  tepi sedikit bergelombang. Bayangan empuk feDropShadow.
- Gerakan 12 fps; tiap frame benda bergeser acak ±1 px dan seed tekstur
  berganti tiap 2 frame, seperti dipindah tangan. Latar karton dicat.

### 03 · Risograph 2 tinta
- Kertas krem (#F3EBDD), hanya dua tinta: biru (#0078BF) dan pink
  fluoresen (#FF48B0); warna lain dari tumpukan keduanya.
- Dua lapisan SVG terpisah ditumpuk `mix-blend-mode: multiply`.
- Isi bidang pola halftone titik dalam beberapa kerapatan; sudut raster
  berbeda per tinta (biru 15°, pink 75°).
- Lapisan pink sengaja meleset 4–6 px dan berputar 0,4° (misregistration).
- Butiran kertas halus di atas semuanya.

### 04 · Lego style (mosaik bata mainan)
- Adegan disusun grid 27×48 sel; tiap sel diwarnai sesuai benda di titik
  tengahnya. Sel sewarna bersebelahan digabung jadi bata 2–4 sel pola
  selang-seling seperti tembok, garis sambungan tipis.
- Tiap sel punya stud bulat di tengah (tepi terang, bayangan kanan bawah);
  tiap bata sorot terang di atas, bayangan di bawah. Warna plastik cerah.
- Gerakan 12 fps, benda berpindah sel demi sel. Kilau plastik menyapu
  diagonal + vignette lembut seperti difoto.

### 05 · Retro anime 90-an (cel animation)
- Langit senja gradasi: biru tua (#2B3990) → ungu (#6C5BC4) → pink
  (#FF8FA8) → jingga (#FFC27A).
- Garis tepi tegas ungu-hitam (#22183A) 3–4 px. Cel shading 2 tingkat
  bertepi tajam; bukit siluet ungu gelap dengan garis cahaya senja.
- Matahari pucat berhalo, bintang kilau 4 sudut berdenyut.
- Overlay butiran film berubah tiap frame, scanline tipis, vignette.
  Gerakan "on twos" 12 fps.

### 06 · Miniatur diorama
- Lanskap mini di atas kotak kayu di meja, difoto makro: permukaan atas
  trapesium berumput, sisi depan kayu berserat.
- Pohon lolipop, rumah mungil, jalan setapak; awan kapas dan matahari
  digantung kawat/benang tipis, balon berayun seperti pendulum.
- Latar dinding hangat blur dengan bokeh. Efek tilt-shift: salinan adegan
  diblur dan ditampilkan hanya atas-bawah via mask gradasi, tengah tajam.
- Bayangan benda samar di rumput ikut bergerak; saturasi naik sedikit.

### 07 · Low poly 3D (three.js)
- three.js CDN r128, semua material `flatShading: true`, loop 8 detik.
- Tanah PlaneGeometry bersegmen, tinggi vertex membentuk bukit, diubah
  non-indexed dan diwarnai per segitiga variasi hijau agar faset terlihat.
- Balon dari potongan LatheGeometry berselang-seling merah/putih,
  keranjang box, tali silinder, penumpang icosahedron.
- Pohon kerucut 6 sisi, awan gabungan icosahedron, matahari emissive.
- Cahaya ambient + hemisphere + directional hangat; langit gradasi CSS
  di belakang kanvas transparan. Kamera fov 44 mengitari pelan ±10°.

### 08 · Paper cutout (kolase kertas)
- Tiap benda potongan kertas bertepi sobek: feTurbulence +
  feDisplacementMap kecil. Inti putih kertas di tepi lewat feMorphology
  dilate berwarna krem di bawah bentuk asli.
- Bayangan jatuh antarlapisan (feDropShadow) agar lapis terangkat.
- Warna kertas kerajinan; lapisan bergoyang parallax beda kecepatan.
- Gerakan 12 fps dengan getaran stop-motion; tekstur serat kertas
  multiply di atas semuanya.

### 09 · Cat air (watercolor)
- Kertas putih hangat (#FBF7EF) bertekstur. Tiap bidang warna difilter:
  feTurbulence frekuensi rendah + displacement (tepi meluber), blur tipis,
  tepi lebih gelap seperti pigmen mengering, granulasi pigmen.
- Warna transparan tumpuk `mix-blend-mode: multiply`. Awan/matahari
  dibiarkan kertas putih (mask), hanya bayangan abu-biru tipis.
- Garis sketsa pensil tipis terlihat di bawah cat, sedikit bergetar.

### 10 · Neon malam hari
- Latar radial ungu-biru gelap (#3A1460 → #07051A), ±40 bintang berkelip.
- Benda hanya garis tabung neon tanpa isi: garis warna 4–5 px + inti
  putih tipis. Glow feGaussianBlur dua lapis (3 px dan 10 px) + feMerge.
- Warna neon: pink, jingga, lavender, cyan, hijau neon; grid lantai
  perspektif magenta bergulir mendekat di bawah bukit depan.
- Saat mulai neon menyala berkedip dengan jeda berbeda tiap benda, lalu
  stabil dengan dengung halus.

## Cara menawarkan ke Joe

- Joe belum tentu hafal nama gaya: sebutkan pilihan dengan bahasa awam
  (mis. "claymation itu seperti plastisin stop-motion").
- Untuk channel hewan purba anak: claymation, paper cutout, cat air, dan
  miniatur diorama paling ramah anak; pixel art dan Lego kuat untuk
  Shorts yang mencolok; neon dan retro anime untuk konten malam/nostalgia.
- Satu adegan bisa dibuat dalam beberapa gaya untuk dibandingkan Joe.
