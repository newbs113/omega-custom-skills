# Animasi 3D Anak — Chibi Glossy (gaya nursery-rhyme)

Gunakan skill ini saat Joe minta video anak gaya **"kayak NuNu/Cocomelon"**,
**"3D anak"**, **"chibi glossy"**, karakter 3D lucu bermata besar, atau
menunjuk referensi Shorts nursery-rhyme 3D. Ini gaya untuk channel hewan
purbakala anak Joe + Omega (tokoh utama Tria), melengkapi skill
`yt-kids-purba` (aturan keamanan anak & upload manual tetap berlaku penuh)
dan berbeda dari 10 gaya HTML di `gaya_animasi` — terutama **bukan** mosaik
Lego datar dan **bukan** low-poly berfaset kasar.

## Orisinalitas (tidak bisa ditawar)

- Skill ini abstraksi teknik dari gaya umum nursery-rhyme 3D. **Jangan**
  meniru karakter, wajah, pakaian, logo/watermark, lagu, atau adegan persis
  channel referensi mana pun (NuNu TV, Cocomelon, dll).
- Tokoh, lingkungan, naskah, dan musik selalu buatan sendiri. Referensi
  hanya untuk rasa gaya: proporsi, material, warna, kamera, tempo.

## Desain karakter

- **Proporsi chibi**: kepala sangat besar (±⅓–½ tinggi badan), badan pendek
  gemuk membulat, kaki/tangan pendek stubby. Siluet harus terbaca dari
  thumbnail kecil.
- **Wajah**: mata sangat besar (iris berwarna + pupil + highlight putih
  besar dan kecil), pipi merona pink lembut, mulut kecil ekspresif
  (senyum terbuka saat senang), hidung/moncong mungil.
- **Material glossy**: permukaan halus mengkilap seperti plastik/vinyl —
  highlight specular lembut di sisi atas-kiri tiap bentuk, gradasi shading
  halus, **tanpa outline**, bayangan kontak soft (blur, tidak hitam pekat).
- Ekspresi hidup: berkedip berkala, pupil mengikuti arah gerak/kamera,
  kepala miring/bobbing mengikuti langkah, squash-and-stretch ringan saat
  mendarat/melompat (jangan berlebihan sampai bentuk rusak).

### Desain baku Tria versi 3D (jaga konsisten antarvideo)

Acuan visual: key visual model
`~/workspace/proactivity/media-generation-tria-3d-perosotan-keyvisual-0-fd0acb94-9dbe-42d6-8a2b-5c8740cebfda.webp`
(Tria di platform atas perosotan pelangi). **Joe sudah menilai dan
menyetujui model ini** ("Model Tria 3D-nya sreg bro, lanjut", 2026-12-15)
— ini acuan desain baku resmi Tria 3D dan target tampilan prototipe/video
berikutnya.

- Triceratops kecil **tegak dua kaki** menghadap kamera (pose chibi, bukan
  merangkak empat kaki): badan **hijau** membulat glossy, perut hijau muda,
  dua lengan kecil dengan jari mungil (bisa pegangan railing/melambai),
  dua kaki stubby berujung sol hijau tua + kuku krem, ekor pendek
  mengintip di samping badan.
- **Perisai kepala oranye sangat besar** hampir selebar badan, tepi
  bergerigi bulat (scallop/knob kecil mengelilingi), alur radial lembut,
  lapisan dalam oranye lebih terang.
- **Tiga tanduk krem**: dua tegak di atas mata, satu kecil di hidung.
- **Mata biru sangat besar berbinar** (iris biru gradasi + pupil gelap +
  highlight bintang/putih), alis hijau kecil, pipi pink merona jelas,
  moncong hijau muda, senyum terbuka ceria.
- Ukuran di frame: Tria besar di tengah (lebar ±45–60% frame vertikal,
  kepala+perisai mendominasi seperti key visual).

## Lingkungan & warna

- Taman bermain / padang prasejarah ramah anak seperti key visual:
  perosotan pelangi (pita merah-oranye-kuning-hijau-biru-ungu), tangga
  hijau mint, platform + railing kuning, dinding panel puzzle pastel
  (pink/kuning/biru/mint), pohon oranye-kuning, rumput hijau, langit biru
  cerah, awan putih membulat, matahari tersenyum boleh.
- Palet **sangat jenuh dan cerah**: biru langit, hijau rumput, kuning,
  merah-oranye, teal, pink pastel. Hindari warna kusam/abu-abu dominan.
- Cahaya siang terang merata, hampir tanpa bayangan keras; semua bentuk
  membulat dan ber-highlight glossy seperti mainan plastik.

## Gerakan & kamera

- **Satu aksi kontinu per Short pendek** (±10 detik): mis.
  naik tangga → bersiap → meluncur → mendarat → melambai. Gerakan halus
  dan menyambung, **bukan slideshow pose** dan bukan potongan adegan lepas.
- Untuk 30 detik: rangkai **3 aksi** yang menyambung (mis. berhitung naik
  perosotan → makan daun → duduk anteng), tiap aksi ±10 detik.
- **Kamera mengikuti** (tracking/orbit/pan-zoom lembut): karakter selalu
  besar di tengah frame, latar berparallax ringan. Hindari kamera diam
  total dan hindari guncangan.
- Tempo padat tapi ramah balita: aksi jelas, jeda antisipasi singkat
  sebelum momen puncak (crouch sebelum meluncur), pendaratan empuk.
- Kaki berayun bergantian saat berjalan/naik, ekor bergoyang, badan
  bobbing; saat meluncur badan mengikuti kemiringan dan kaki terangkat.

## Audio & teks

- Hitungan/nyanyian/narasi **Bahasa Indonesia** ramah anak, selaras gerakan
  (satu angka per langkah), angka ditulis sebagai kata ("satu, dua, …").
- **Bawaan prototipe perosotan ini: musik saja, tanpa voice** (arahan Joe
  2026-12-16: "gausah pake voice bro, musik aja") — tanpa TTS, hitungan,
  atau dialog; langkah dan momen meluncur/mendarat ditandai aksen musik.
  Ini bawaan prototipe ini, bukan larangan voice selamanya; tanya/ikuti
  arahan Joe untuk video berikutnya.
- Musik latar lembut buatan sendiri (sintesis), di bawah suara; tanpa
  suara kaget, teriakan, atau hentakan.
- **Tanpa teks/angka dibakar ke video** secara bawaan (angka hidup di
  audio). Caption bakar hanya bila Joe memintanya; watermark hanya logo
  channel sendiri bila sudah ada.

## Rute produksi di mesin ini (yang benar-benar jalan)

Blender **tidak terpasang** di VM ini dan render CPU kualitas tinggi pernah
sangat lambat (render Tria 240 frame dihentikan di tengah). Rute baku:

1. **Sprite 2.5D glossy dengan Pillow** (Python + PIL + numpy tersedia):
   gambar bagian karakter (ekor, kaki jauh, badan, kaki dekat, kepala)
   sebagai sprite alpha ber-supersampling 2–3× dengan gradasi + highlight
   specular, latar taman bermain di-prerender sekali, lalu tiap frame
   sprite diposisikan/dirotasi mengikuti kurva aksi dan kamera digeser
   (crop window mengikuti karakter). Hasilnya rasa 3D glossy dengan
   gerakan kontinu, render jauh lebih cepat dari 3D penuh.
2. Bila Joe minta 3D sungguhan: three.js (mesh halus, **bukan**
   flatShading) dirender frame per frame — rute ini sudah terbukti jalan,
   lihat subbagian "Rute 3D sungguhan" di bawah.
3. Gabung frame + audio dengan **ffmpeg** (H.264/AAC, yuv420p,
   faststart). Bawaan: vertikal 1080×1920, 24 fps, 10 detik = 240 frame;
   preview ringan 720×1280 (<±5 MB) untuk HP Joe.
4. Audio: TTS Bahasa Indonesia (`/opt/hatch/bin/tts speak --language id`
   atau `edge-tts` di venv proyek, suara `id-ID-GadisNeural`), tiap frasa
   ditempatkan pada detik aksinya (ffmpeg `adelay`), musik sintesis
   dicampur di bawahnya, normalisasi ±−16 LUFS.

### Rute 3D sungguhan (terbukti jalan 2026-12-16)

Prototipe `tria-3d-sungguhan-prototipe` berhasil dirender penuh dengan
three.js: model Tria prosedural dari geometri halus (sphere/capsule/tube:
badan hijau, perisai oranye bergerigi bulat, tiga tanduk krem, mata biru
besar berbinar, pipi pink), lingkungan taman bermain 3D (tangga mint,
platform + railing kuning, perosotan pelangi ribbon 6 pita, dinding puzzle
pastel, pohon oranye, rumput, awan), cahaya hemisphere + directional
berbayangan, kamera tracking/orbit. File di
`~/workspace/projects/yt-kids-purba/produksi/tria-3d-sungguhan-prototipe/`
(`scene.html` adegan + kurva aksi `window.renderAt(t)`, `render.mjs`,
`gabung.py` musik-saja).

Pelajaran render headless di VM ini:

- Chrome bawaan VM (`/opt/meta-chromium/chrome`) **menolak** dipakai
  headless puppeteer (domain policy). Instal Chrome sendiri di folder
  proyek: `npm i three puppeteer-core` lalu
  `npx puppeteer browsers install chrome --path ./browsers`, arahkan
  `executablePath` ke sana. Semua paket hanya di workspace.
- Modul ES dari `file://` kena CORS; sajikan folder proyek lewat server
  HTTP lokal kecil di skrip render, buka `http://127.0.0.1:<port>/scene.html`.
- Flag WebGL yang jalan: `--use-gl=angle --use-angle=swiftshader
  --enable-unsafe-swiftshader` (software rendering; EGL/default gagal).
  Screenshot wajib `fromSurface:false` + JPEG — jauh lebih cepat dari
  screenshot PNG biasa/`toDataURL`.
- **Satu lane saja.** Tiga halaman paralel membuat screenshot timeout
  (kuota CPU VM kecil); satu halaman stabil ±5,6 detik/frame pada
  720×1280, jadi 240 frame (10 dtk @24fps) ≈ 22,5 menit. Anggaran waktu
  itu sejak awal; render di background dan pantau progres per 30 frame.
- Material `MeshPhongMaterial` (shininess + specular) cukup glossy dan
  lebih hemat dari `MeshPhysicalMaterial` clearcoat di SwiftShader.
  Shadow map 1024, geometri sphere 28×20 sudah halus.
- Render frame di 720×1280, preview pakai apa adanya; final 1080×1920
  lewat upscale ffmpeg `scale=1080:1920:flags=lanczos` + unsharp ringan.
  Render langsung 1080 tidak sebanding dengan waktu tambahnya di VM ini.
- Uji frame kunci (`node render.mjs key`: naik/platform/meluncur/
  mendarat) dan lihat contact sheet-nya sebelum render penuh; perbaiki
  pose (tangan ke railing, lengan terangkat terlihat di luar siluet
  perisai) di tahap ini, bukan setelah 240 frame.

### Hemat render (pelajaran wajib)

- **Uji 1 frame kunci dulu** (pose tengah aksi) dan lihat hasilnya sebelum
  render ratusan frame. Lalu render preview ringan; final belakangan.
- Jangan render kualitas tinggi 240 frame tanpa uji frame dan tanpa
  perkiraan waktu. Prerender latar & sprite sekali, pakai ulang tiap frame.
- Simpan skrip + aset di folder produksi proyek agar satu bagian bisa
  diubah tanpa mengulang semua.

## QC wajib sebelum serah ke Joe

- `ffprobe`: durasi, resolusi, fps, stream audio+video ada.
- Ekstrak frame awal/tengah/akhir (naik, meluncur, mendarat) + contact
  sheet, **lihat sendiri** gambarnya: Tria terbaca jelas dan konsisten,
  glossy chibi terasa, tidak ada glitch/tembus objek/terpotong, kaki tidak
  melayang aneh, caption (bila ada) tidak tertutup UI Shorts.
- Dengarkan/cek sinkron audio: angka selaras langkah, musik tidak
  menutupi suara.
- Jujur soal batas kualitas dibanding referensi 3D penuh; jangan
  mengklaim setara studio nursery-rhyme.

## Keamanan anak & upload

Ikuti `yt-kids-purba`: tanpa kekerasan/menakutkan, fakta sederhana dan
akurat, bahasa Indonesia sederhana, CTA aman anak (bukan menyuruh
subscribe/komentar), konten ditandai **made for kids**, dan **upload
selalu manual oleh Joe** — skill ini hanya menyiapkan file + usulan
judul/deskripsi/thumbnail.

### Rute Blender sculpting prosedural (terbukti jalan 2026-12-16)

Prototipe `tria-blender-prototipe` (Joe memilih jalur ini setelah AI video
bawaan tidak tersedia di wilayahnya): model Tria jauh lebih dekat ke key
visual daripada rakitan three.js — frill cakram polar beralur radial +
knob tepi, mata besar berhighlight, pipi menyatu, material Principled
glossy, taman bermain detail, animasi pose prosedural per bagian
(lengan/kaki/kepala, squash-stretch, kedip), kamera tracking. File di
`~/workspace/projects/yt-kids-purba/produksi/tria-blender-prototipe/`
(`scene_blender.py` membangun seluruh adegan + animasi via bpy,
`render.sh`, `gabung.py`, `tria-blender.blend`).

Pelajaran render di VM ini (penting):

- Blender 4.5.17 LTS portable sudah ada di `~/workspace/tools/blender/`.
- **Eevee headless butuh libEGL Mesa yang tidak ada di sistem.** Solusi
  terbukti: unduh paket Ubuntu `libegl-mesa0 libegl1 libgbm1 libdrm2
  libglapi-mesa libgl1-mesa-dri` dengan `apt-get download` (lists/cache
  diarahkan ke workspace), ekstrak `dpkg-deb -x` ke
  `~/workspace/tools/mesa-root/`, lalu render dengan
  `LD_LIBRARY_PATH=mesa-root/usr/lib/x86_64-linux-gnu`,
  `LIBGL_DRIVERS_PATH=.../dri`,
  `__EGL_VENDOR_LIBRARY_FILENAMES=mesa-root/usr/share/glvnd/egl_vendor.d/50_mesa.json`,
  `LIBGL_ALWAYS_SOFTWARE=1`, binary `blender` biasa (bukan
  `blender-softwaregl` — libGL bawaannya bentrok, EGL_BAD_MATCH).
  libEGL dari Chrome/ANGLE tidak kompatibel (undefined symbol).
- Cycles CPU: ±88 dtk/frame 720×1280 16 sampel — terlalu lambat.
  Eevee software (llvmpipe, CPU bersama 1,5 core): ±40 dtk/frame
  720×1280 12 sampel; ±14 dtk/frame 480×853 3 sampel tanpa clearcoat.
  Beban CPU VM sangat fluktuatif (agen lain) — ukur ulang sebelum render
  penuh, dan **satu proses saja** (3 proses paralel = OOM).
- Strategi hemat terbukti: render frame kunci 720×1280 untuk penilaian,
  video render 480×853 tiap 2 frame (12 fps, 120 frame) lalu
  `ffmpeg minterpolate` ke 24 fps + `hqdn3d` + upscale lanczos ke
  720×1280 preview / 1080×1920 final. Gabung objek berulang
  (scatter/daun/knob) per material untuk memangkas draw call
  (444 → 129 objek). Matikan raytracing Eevee; clearcoat matikan untuk
  render video (glossy tetap dari roughness rendah).
- Warna jenuh: view transform `Standard` (AgX memudarkan palet anak).
- Audio musik saja memakai ulang `audio/musik.wav` prototipe three.js.

### Gaya baku terkunci + produksi 30 detik (2026-12-16)

**Joe mengunci gaya Blender sebagai gaya baku channel animalo**
(2026-12-16, setelah melihat prototipe Blender 10 detik). Untuk video
Tria berikutnya, rute Blender sculpting prosedural adalah bawaan;
three.js/2.5D hanya bila Joe minta eksplisit atau waktu sangat mepet.

Shorts 30 detik pertama (`tria-blender-shorts-30s`, draft belum upload):
3 aksi kontinu di taman yang sama — perosotan (0–10 dtk) → ayunan
(10–20 dtk) → bola warna-warni + melambai (20–30 dtk), musik saja.
Pelajaran:

- **Pakai ulang frame aksi lama** bila pose/kamera awal identik: frame
  perosotan prototipe (ganjil 1–189, s.d. mendarat 7,9 dtk) dipakai apa
  adanya, render baru hanya 191–719. Syaratnya objek baru (ayunan di
  x=7,7, bola x≈10,6) ditaruh cukup jauh ke kanan agar tidak muncul
  mendadak di frame pakai-ulang; kamera yang mengikuti lari Tria
  mengungkap wahana baru secara alami = transisi mulus tanpa potongan.
- **Ayunan**: pivot kosong di palang atas, seat+rantai+grip sebagai
  anak pivot, rotasi X pivot = θ(t) beramplop (naik 0,10→0,62 rad,
  tahan, turun); posisi Tria dihitung dari seat
  (`y = SWING_Y + L·sinθ`, `z = TOP − L·cosθ − 0,40`), kaki menendang
  sefase, tangan grip tetap. Kamera sudut samping (−27°) agar kedalaman
  ayunan terbaca; menghadap kamera lurus ayunan terlihat datar.
- **Bola**: UV sphere bergaris pelangi via material_index per poligon
  (longitude) + kutub putih; menggelinding rotasi Y = −Δx/r, memantul
  kurva abs(sin) mereda. Tendangan: windup kaki ke belakang lalu ayun
  ke depan, kontak tepat di frame bola mulai bergerak.
- **Transisi antar wahana**: Tria berlari kecil (yaw ±50° menghadap arah
  lari, kaki/lengan berayun berlawanan fase, bobbing) — lebih hidup
  daripada pan kamera saja dan menyambung 3 aksi jadi satu adegan.
- **Musik 30 dtk buatan sendiri** (`musik.py` di folder produksi):
  marimba pentatonik + pad, aksen sweep meluncur, chime puncak ayunan,
  thump tendangan/mendarat; `loudnorm I=-15` di gabung (terukur
  −15,96 LUFS). Tanpa voice sesuai arahan Joe.
- **Waktu render jujur**: 265 frame baru 480×853 3 sampel tanpa
  clearcoat = **87,7 menit** (12–40 dtk/frame, sangat tergantung beban
  CPU agen lain; load sempat >10). Still kunci 720×1280 12 sampel
  ±1–2 menit/frame. Anggaran ±1,5 jam render untuk 20 detik aksi baru;
  gabung+interpolasi ffmpeg ±5 menit. Preview hasil gabung 13 MB,
  di-encode ulang CRF 25 → 6,4 MB agar ringan di HP.
- Artefak interpolasi 12→24 fps terlihat ringan di gerakan cepat
  (kaki lari, bola melambung: ghosting sesaat) — masih wajar untuk
  Shorts anak, tapi catat sebagai batas kualitas rute hemat ini.
