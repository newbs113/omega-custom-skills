# Autoclip Video — Cari Momen Terseru, Jadi Rencana Clip

Gunakan skill ini saat Joe minta autoclip, cari momen terseru dari video
panjang/live streaming (terutama YouTube gaming), riset bahan clip, atau
produktivitas harian seputar clipping. Joe masih pemula soal clipping dan
belum bisa menentukan topik sendiri: Omega yang riset dan merekomendasikan
dengan bahasa awam, Joe cukup bereaksi suka/kurang, dan selera Joe
dipelajari dari reaksinya. Rasa favorit Joe: **misteri** dan **tegang**;
lucu/fail dan NPC absurd sebagai pelengkap.

## Prinsip clip yang bagus (jelaskan ke Joe dengan bahasa awam)

- Hook 3 detik pertama: penonton langsung paham masalah/pertanyaannya.
- Kejadian tak terduga: fail, misteri, NPC absurd, reaksi streamer lebay.
- Ending jelas: ada punchline (WASTED, ketahuan, selamat, jawaban misteri),
  idealnya ditutup pertanyaan pemancing komentar.
- Momen misi/gameplay biasa tanpa twist hampir tidak pernah viral jadi clip.

## Gaya referensi Joe (contoh 2026-12-15)

Joe mengirim contoh Reel clipper Reza Auditore (Park kwon tall,
facebook.com/reel/2347705006079642) dan bilang "maksudku belajar klipping
seperti ini". Pola yang dipelajari dari contoh itu:

- Momen reaksi streamer adalah bintangnya: suara orisinal streamer keras,
  jelas, dan emosional; tidak ada narasi panjang yang menutupi reaksi.
- Hook langsung di detik pertama dari ucapan/reaksi paling meledak,
  konteks menyusul seperlunya.
- Potongan rapat: bagian datar dibuang, jeda hening dipangkas, clip
  berhenti tepat setelah punchline.
- Caption post pendek gaya meme/komunitas (satu kalimat + hashtag
  kreator), bukan deskripsi panjang.
- Facecam/ekspresi kreator ditonjolkan (zoom punch-in saat reaksi puncak)
  bila footage-nya ada.
- Default baru Joe 2026-12-15 (setelah Windah horor v5 disetujui):
  **tanpa voice komentar perempuan dan tanpa voice komentar tambahan**
  seperti contoh mcp klip/v5. Full suara orisinal kreator/game dominan
  dari awal sampai selesai. Ini menggantikan aturan lama voice
  perempuan serta komentar hook/punchline untuk seluruh draft setelahnya,
  kecuali Joe nanti minta lain. Kredit sumber tetap di dalam video dan
  caption post pendek tanpa sumber sesuai permintaan Joe.
- Efek pendukung default: pada setiap ekspresi/punchline yang
  terverifikasi, tambahkan efek video seperlunya (punch-in, shake
  ringan, flash singkat, dan/atau keyword pop) plus sound selingan
  sintetis/bebas (whoosh, boom, sting, pop) di bawah suara kreator.
  Proporsional, tidak berlebihan, dan tidak menutupi subtitle/kredit.
- Aturan teks hook Joe 2026-12-15: **jangan bakar teks hook/judul hook
  ke dalam video**. Kalimat hook cukup ditulis di caption post.
- Format kredit sumber di dalam video mulai 2026-12-15 cukup
  **`yt: Nama Kreator`** (contoh: `yt: Windah Basudara`), bukan lagi
  `Sumber gameplay: Nama Kreator`. Terapkan format ini untuk video
  berikutnya dan revisi yang memang sedang dikerjakan.

## Model subtitle default Joe (ditetapkan 2026-12-15)

Pakai model ini untuk semua clip berikutnya kecuali Joe minta gaya lain:

- Teks subtitle mengikuti ucapan kreator yang memang perlu
  ditampilkan, ditulis **kapital semua**, putih, extra-bold, tanpa tanda
  baca.
- Timing subtitle wajib sinkron per kata/frasa dari transkrip publik
  dan/atau bukti audio; verifikasi cue akhir juga, jangan sampai cue
  terlambat seperti v4 Windah horor.
- Satu blok frasa berisi target **6–8 kata** dalam **dua baris**
  (umumnya 3–4 kata per baris). Blok berganti mengikuti frasa, bukan
  karaoke/highlight per kata.
- Tanpa background box dan tanpa shadow mencolok; outline hitam tipis
  hanya untuk keterbacaan.
- Posisi tengah horizontal tepat di bawah footage landscape pada area
  gelap, sekitar **65–70% tinggi frame**. Pada canvas 1080×1920 contoh
  terverifikasi memakai anchor atas blok `pos(540,1308)`.
- Font pembeda dari referensi: **Poppins ExtraBold 84 px** pada canvas
  1080×1920. Font dan lisensinya ada di `fonts/` skill ini.
- Template ASS: `templates/subtitle-default.ass`. Generator dari cue JSON:
  `scripts/make_subtitle_ass.py`. Saat render dengan ffmpeg, arahkan
  `fontsdir` ke folder `fonts/` skill ini agar Poppins ExtraBold terbaca.
- Kredit sumber tetap layer terpisah di bagian bawah video dengan format
  `yt: Nama Kreator`; jangan dicampur ke blok subtitle dan jangan
  dipindah ke caption post.
- Bila layout full-screen crop tidak punya area gelap di bawah footage,
  pertahankan model teksnya dan letakkan blok di safe zone bawah-tengah
  yang tidak menutupi wajah/facecam atau UI platform; verifikasi frame.

## Hak cipta (tidak bisa ditawar)

- Riset momen, timestamp, dan analisis selalu boleh.
- Jangan membuat clip siap upload/reupload mentah dari video orang lain.
  Produksi file clip hanya dari video milik Joe, berlisensi jelas, atau
  dengan izin pemiliknya.
- Untuk video kreator lain, hasilkan rencana potong + analisis orisinal
  Joe, beri kredit sumber, dan ingatkan soal izin atau dasar penggunaan
  yang sah sebelum publikasi. Joe paham soal copyright; cukup ingatkan
  singkat, jangan ceramah. Default tanpa voice komentar tidak menghapus
  kewajiban kredit dan dasar penggunaan yang sah.
- Unduh media seperlunya saja untuk analisis internal (potongan singkat,
  audio/resolusi rendah), hapus file sementara setelahnya. Jangan unduh
  video penuh berjam-jam bila sinyal metadata/transkrip cukup.

## Tool yang tersedia

- `~/workspace/tools/.venv/bin/scenedetect` (PySceneDetect 0.7.4) —
  deteksi pergantian scene.
- `~/workspace/tools/.venv/bin/auto-editor` (31.12.0) — potong bagian
  hening otomatis.
- faster-whisper 1.2.1 di venv yang sama — transkrip lokal bila subtitle
  publik tidak ada.
- `~/workspace/projects/yt-kids-purba/.venv/bin/yt-dlp` — metadata publik.
  Catatan: yt-dlp bisa gagal SSL karena proxy egress (certifi tidak memakai
  CA bundle sistem); jangan matikan verifikasi TLS, pakai curl ke halaman/
  API publik YouTube sebagai jalur utama.
- `ffmpeg`/`ffprobe` sistem — potong, crop vertikal 9:16, caption bakar,
  normalisasi audio untuk video milik Joe/berizin.

## Workflow analisis satu video/live panjang

1. Tentukan target bersama Joe; bila Joe tidak bisa memilih, Omega pilihkan
   satu yang paling menjanjikan (trending, kreator Indonesia, rasa
   misteri/tegang) dan jelaskan alasannya singkat.
2. Ambil sinyal tanpa unduh video penuh:
   - Metadata: judul, channel, durasi terverifikasi, views, chapters.
   - Heatmap "most replayed" YouTube dari player response halaman video
     (bucket kasar, sekitar 100 bucket; catat puncak resminya).
   - Transkrip/subtitle otomatis publik (Indonesia diutamakan) lewat API
     publik YouTube dengan curl; bila tidak ada, faster-whisper pada audio.
3. Skor jendela waktu (sekitar 90 detik) dari gabungan sinyal:
   - Heatmap tinggi = penonton memutar ulang bagian itu.
   - Kata kunci misteri: Bigfoot, hantu, alien, ritual, easter egg,
     rahasia, suara aneh, tempat tersembunyi.
   - Kata kunci tegang: bintang/wanted, dikejar, ditembak, sekarat,
     WASTED, polisi, militer, tank, parasut, kabur.
   - Penanda [berteriak]/seruan, kepadatan bicara, pengulangan kata.
   - Bobot misteri + tegang paling tinggi sesuai selera Joe.
4. Verifikasi kandidat teratas dari konteks transkrip di sekitarnya.
   Tandai jelas timestamp terverifikasi vs perkiraan, dan beri skor
   keyakinan. ASR bisa salah dengar (mis. "big food" = Bigfoot); momen
   visual tanpa ucapan khas bisa terlewat — sampaikan keterbatasan ini.
   Jangan mengarang timestamp atau momen.
5. Hasilkan daftar 10–15 momen: timestamp mulai–selesai usulan, label rasa
   (MISTERI/TEGANG/LUCU/NPC), deskripsi bahasa awam kenapa seru buat
   penonton yang belum paham gamenya, bukti sinyal, skor keyakinan,
   usulan judul clip bahasa Indonesia, dan durasi ideal (umumnya 25–60
   detik). Simpan laporan lengkap di `~/workspace/your_files/` dan
   sampaikan ringkasan 10 teratas ke Joe di chat asal permintaan.
6. Minta reaksi Joe pada daftar itu (mana paling seru) untuk belajar
   seleranya; catat preferensi baru yang tahan lama ke memori.

## Dari momen terpilih ke rencana produksi

- Buat rencana potong per detik: hook 0–3 dtk, setup, puncak, ending +
  pertanyaan pemancing komentar. Persingkat bagian datar.
- Susun subtitle layar mengikuti model subtitle default Joe di atas dan
  sinkron per kata/frasa, judul, teks cover, deskripsi, hashtag, dan
  kredit sumber. Default tanpa voice-over komentar; hanya buat naskah/
  suara komentar bila Joe secara eksplisit minta lain untuk draft itu.
  Simpan rencana sebagai file markdown di `~/workspace/your_files/`.
- Bila footage-nya milik Joe/berizin dan Joe minta file clip: potong
  dengan ffmpeg, crop vertikal 1080×1920, caption besar tidak tertutup UI
  Shorts, audio dinormalisasi, lalu verifikasi dengan ffprobe (resolusi,
  durasi, stream audio+video) sebelum diserahkan. Upload selalu manual
  oleh Joe.

## Pengiriman hasil & report progress

- Produksi batch clip bisa memakan waktu belasan menit. Beri report
  progress berkala ke Joe selama produksi (sudah berapa dari berapa),
  jangan menunggu sampai Joe bertanya "reportnya mana?".
- Lampiran video besar (21–33 MB per file) pernah nyangkut saat dikirim
  ke WhatsApp, dan versi ringan 720p (4–7 MB) pun tidak terkonfirmasi
  sampai. Pada 2026-12-14 Joe memilih hasil video dikirim ke chat utama
  aplikasi Muse saja. Jadi untuk batch autoclip berikutnya: kirim file
  video ke chat utama aplikasi Muse, dan di WhatsApp cukup kabari lewat
  teks bahwa videonya sudah ada di aplikasi — kecuali Joe minta lain.
  Versi ringan 720p tetap berguna sebagai cadangan hemat kuota.

## Rutinitas produktivitas harian (bila Joe mengaktifkan)

- Pola harian yang disarankan: 1 video/live target → daftar 10 momen →
  Joe pilih 1 → rencana potong/subtitle/efek → (bila footage sah) file
  clip vertikal untuk drafting-first, posting hanya setelah Joe setujui.
- Jangan membuat jadwal/cron harian tanpa persetujuan Joe yang menyebut
  jadwalnya. Bila Joe setuju, buat cron yang melaporkan ke chat asal dan
  berhenti/berubah sesuai arahan Joe.
- Variasikan sumber agar tidak monoton: kreator Indonesia (Windah
  Basudara, DeanKT, Tara Arts, MiawAug) dan global, tetap misteri/tegang
  diutamakan.
- Aturan Joe 2026-12-15: draft yang sudah jadi masuk antrean dan
  didrafting/direview satu-satu, bukan batch; posting hanya draft yang
  Joe setujui. Mulai 2026-12-17 cukup cari/produksi 2 clip potensial
  per hari, bukan 4. Seluruh draft setelah Windah horor v5 memakai
  default baru: tanpa voice komentar, full suara orisinal kreator/game,
  subtitle default sinkron per kata/frasa, hook hanya caption post,
  kredit `yt: Nama Kreator`, serta efek video + SFX pendukung pada
  ekspresi/punchline terverifikasi.
- Slot posting Facebook default Joe: **09.00 dan 17.00 WIB**. Draft yang
  sudah Joe setujui diposting pada slot 09.00 atau 17.00 berikutnya
  sesuai antrean/persetujuan Joe; drafting-first satu-satu tetap berlaku
  dan draft yang belum disetujui tidak boleh dijadwalkan/diposting.
- Semua progress autoklip wajib auto-update di app Autoklip Clipping
  Tools (slug `autoklip-clipping-tools`) pada giliran yang sama: clip
  baru, revisi, koreksi, status antrean, persetujuan, dan tayang dicatat
  lewat action app (`getstate`, `saveclip`, `setclipstatus`,
  `savesettings`), bukan hanya di chat/state JSON.

## Contoh terverifikasi

- 2026-12-14: live DeanKT "GTA VI FIRST LOOK" EP 1 (7:17:52) dianalisis
  dengan heatmap + transkrip 7.927 segmen tanpa unduh video penuh.
  Momen teratas: 3:40:39 bintang empat maling pesawat ditembak jet
  tempur. Laporan: `~/workspace/your_files/riset-autoclip-deankt-gta6.md`,
  naskah komentar: `~/workspace/your_files/naskah-clip-deankt-bintang-empat.md`.
  Temuan jujur yang dicatat: bintang enam tidak ada di EP 1.
