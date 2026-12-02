# PRD — MrPotato — V1

Status: **Draft untuk review Master**
Tanggal: 2026-11-27
Sumber utama: `MAD-UTS.pdf` — Ujian Tengah Semester, Mata Kuliah Mobile Application Development (bagian A–I, Tabel 1–4)
Sumber pendukung: inventaris folder `MrPotato/` (11 file PNG, semuanya 367×428 px)

> Dokumen ini adalah *product requirements*, bukan kode. Belum ada implementasi, build, atau pengujian yang dijalankan.

---

## 1. Ringkasan Eksekutif

MrPotato adalah aplikasi Android **native Java**, **satu Activity**, yang menampilkan karakter Mr. Potato hasil menumpuk 11 gambar PNG. Pengguna dapat menampilkan atau menyembunyikan 10 bagian tubuh melalui CheckBox. Di bagian atas layar ditampilkan identitas pembuat: foto profil, nama lengkap, dan NIM.

Aplikasi ini bukan produk komersial, melainkan **artefak UTS take-home**. Keberhasilan diukur dari terpenuhinya rubric penilaian dosen (Tabel 4), kelengkapan laporan PDF, dan repository GitHub yang valid.

**Target nilai:** 100/100 dari rubric inti, dengan opsi bonus maksimal +5.

---

## 2. Konteks dan Tujuan

### 2.1 Masalah yang diselesaikan
Project ini menguji kemampuan mahasiswa dalam:
- merancang hierarki view Android (LinearLayout, FrameLayout, weight, gravity);
- mengelola resource (`strings.xml`, `colors.xml`, `dimens.xml`, style);
- menangani event `CheckBox` di Java;
- mengatur visibilitas view;
- memberikan umpan balik (`Toast`, `Log.d`);
- mendokumentasikan proses dan siklus hidup Activity.

### 2.2 Tujuan produk
| Tujuan | Turunan dari |
|---|---|
| Tampil karakter utuh saat aplikasi dibuka | PDF bagian B.3 |
| 10 bagian tubuh bisa toggle berulang kali | PDF bagian B.4 |
| Identitas mahasiswa tampil di atas | PDF bagian B.1 |
| Tanpa hard-coded teks/warna di layout | PDF Tabel 2 — Resource |
| Artefak pengumpulan lengkap & dapat dibuka | PDF bagian G |

### 2.3 Pengguna
- **Mahasiswa pembuat** — menjalankan aplikasi, merekam demo 1–2 menit, menyiapkan laporan.
- **Dosen evaluator** — menguji langsung, memeriksa repo, laporan, dan klarifikasi lisan.

---

## 3. Scope

### 3.1 In Scope (V1)
- Satu layar, satu `MainActivity`.
- Identitas: `ImageView` foto profil + `TextView` nama + NIM.
- `FrameLayout` berisi `imgBody` + 10 `ImageView` bagian tubuh.
- 10 `CheckBox` berlabel sesuai Tabel 1 PDF.
- Kondisi awal: semua CheckBox tercentang, karakter tampil lengkap.
- `Toast` + `Log.d` pada setiap perubahan CheckBox.
- Log siklus hidup Activity.
- Resource terpusat dan minimal satu style yang dipakai ulang.
- Tampilan rapi di potret dan lanskap.
- Repository GitHub publik + ≥8 commit bertahap + `.gitignore`.
- Laporan PDF + video demo + pernyataan orisinalitas.

### 3.2 Out of Scope
| Item | Alasan penundaan |
|---|---|
| Database / penyimpanan data | PDF bagian A: tidak diperlukan |
| Jaringan / API / autentikasi | PDF bagian A: tidak diperlukan |
| Library pihak ketiga | PDF bagian A: tidak diperlukan |
| Kotlin / Jetpack Compose / Material 3 | PDF menentukan Java native |
| Multi-Activity / Navigation | PDF menentukan satu Activity |
| Mengedit file gambar | PDF bagian B: aset dipakai apa adanya |
| Animasi, drag-and-drop, drag warna | Tidak diminta |
| Tombol Tampilkan Semua / Sembunyikan Semua | Bonus opsional, bukan MVP — lihat `MVP.md` |
| Penggunaan AI untuk menulis kode | **Dilarang** oleh PDF bagian H.4 |

---

## 4. Requirement Fungsional

| ID | Requirement | Kriteria penerimaan | Rubric |
|---|---|---|---|
| FR-01 | Bar identitas menampilkan foto profil, nama lengkap, NIM milik sendiri | Ketiga elemen tampil; foto berasal dari `res/drawable`; data bukan milik orang lain | 4 |
| FR-02 | Karakter dirakit dari 11 PNG dalam satu `FrameLayout` | `body.png` selalu tampil; 10 overlay sejajar pas karena kanvas sama (367×428) | 2 |
| FR-03 | 10 CheckBox dengan label bagian tubuh | Label: Tangan, Telinga, Mata, Alis, Kacamata, Topi, Mulut, Kumis, Hidung, Sepatu | 3 |
| FR-04 | Centang = tampil, tidak centang = sembunyi, dapat diulang | Status berubah sesuai CheckBox tanpa crash setelah beberapa kali toggle | 3 |
| FR-05 | Kondisi awal lengkap | Saat `onCreate`, semua CheckBox tercentang dan semua bagian tampil | 3 |
| FR-06 | Umpan balik Toast | Contoh: `Topi ditampilkan` / `Topi disembunyikan` | 5 |
| FR-07 | `Log.d` pada perubahan CheckBox + log siklus hidup | Logcat menunjukkan perubahan dan `onCreate`–`onDestroy` | 5 |
| FR-08 | Visibilitas memakai `setVisibility` | Pilihan `GONE` atau `INVISIBLE` dijelaskan di Bab 3 laporan | 3 |
| FR-09 | Resource terpusat | Semua teks di `strings.xml`, warna di `colors.xml`, ukuran di `dimens.xml`, ≥1 style dipakai ulang, tanpa hard-code di layout | 6 |
| FR-10 | Layout sesuai struktur | Root LinearLayout horizontal; nested LinearLayout identitas; FrameLayout karakter; weight & gravity terpakai; tidak ada elemen terpotong di potret/lanskap | 2 |
| FR-11 | Kualitas kode Java | Konvensi Java, Javadoc singkat `MainActivity`, komentar pada bagian penting, listener rapi/konsisten | 7 |
| FR-12 | Artefak pengumpulan | Repo publik `UTS-MAD_NIM_NamaLengkap`, ≥8 commit, `.gitignore` benar, PDF `Laporan_UTS-MAD_NIM_NamaLengkap.pdf`, tautan dapat dibuka, video 1–2 menit, pernyataan orisinalitas | 1, 8 |
| FR-13 (bonus) | Tombol Tampilkan Semua / Sembunyikan Semua | Kedua tombol menyinkronkan seluruh CheckBox dan tampilan | +5 |

---

## 5. Spesifikasi UI

### 5.1 Hierarki view usulan

```
LinearLayout (root, horizontal, weightSum)
├── LinearLayout (identitas, gravity center_vertical)
│   ├── ImageView  @+id/imgProfil
│   └── LinearLayout (vertical)
│       ├── TextView @+id/tvNama
│       └── TextView @+id/tvNim
└── FrameLayout (@+id/frameMrPotato, layout_weight=1)
    ├── ImageView @+id/imgBody        (selalu tampil)
    ├── ImageView @+id/imgArms
    ├── ImageView @+id/imgEars
    ├── ImageView @+id/imgShoes
    ├── ImageView @+id/imgHat
    ├── ImageView @+id/imgEyes
    ├── ImageView @+id/imgEyebrows
    ├── ImageView @+id/imgGlasses
    ├── ImageView @+id/imgNose
    ├── ImageView @+id/imgMustache
    └── ImageView @+id/imgMouth

LinearLayout (konten bawah, vertical)
└── CheckBox ×10: cbArms, cbEars, cbEyes, cbEyebrows,
                  cbGlasses, cbHat, cbMouth, cbMustache,
                  cbNose, cbShoes
```

> Catatan: PDF menentukan root **horizontal**. Panel CheckBox ditempatkan di bawah karakter; detail pembagian weight perlu divalidasi saat implementasi agar tidak terpotong di lanskap.

### 5.2 Pemetaan aset (Tabel 1 PDF + folder `MrPotato/`)

| No | File | Bagian | ImageView | CheckBox | Label Teks |
|---|---|---|---|---|---|
| 1 | `body.png` | Badan | `imgBody` | — | — |
| 2 | `arms.png` | Tangan | `imgArms` | `cbArms` | Tangan |
| 3 | `ears.png` | Telinga | `imgEars` | `cbEars` | Telinga |
| 4 | `eyes.png` | Mata | `imgEyes` | `cbEyes` | Mata |
| 5 | `eyebrows.png` | Alis | `imgEyebrows` | `cbEyebrows` | Alis |
| 6 | `glasses.png` | Kacamata | `imgGlasses` | `cbGlasses` | Kacamata |
| 7 | `hat.png` | Topi | `imgHat` | `cbHat` | Topi |
| 8 | `mouth.png` | Mulut | `imgMouth` | `cbMouth` | Mulut |
| 9 | `mustache.png` | Kumis | `imgMustache` | `cbMustache` | Kumis |
| 10 | `nose.png` | Hidung | `imgNose` | `cbNose` | Hidung |
| 11 | `shoes.png` | Sepatu | `imgShoes` | `cbShoes` | Sepatu |

Semua PNG berukuran **367×428 px**, sehingga dapat ditumpuk tanpa manipulasi ukuran file.

### 5.3 Urutan tumpukan usulan (belakang → depan)

`body → arms → ears → shoes → hat → eyes → eyebrows → glasses → nose → mustache → mouth`

Alasan: badan dan anggota gerak menjadi dasar siluet; aksesori luar (topi, sepatu) di atas badan; elemen wajah berada paling depan agar tetap terbaca saat ditumpuk. **Urutan ini perlu divalidasi secara visual** setelah dijalankan di emulator/perangkat, karena PDF tidak menentukan urutan pastinya.

### 5.4 Tema warna
Tema/warna ditentukan dari NIM sesuai ketentuan halaman sampul laporan (PDF bagian F). Belum bisa dikunci karena NIM belum diberikan — lihat Open Question Q1.

---

## 6. Requirement Non-Fungsional

| ID | Requirement |
|---|---|
| NFR-01 | Proyek Android Studio bernama `MrPotato`, bahasa **Java**, satu `MainActivity`, **minSdk API 24**. |
| NFR-02 | Tanpa database, penyimpanan, jaringan, atau library tambahan. |
| NFR-03 | Penamaan Java: class PascalCase, method/variabel camelCase, konstanta UPPER_CASE; id view konsisten. |
| NFR-04 | Javadoc singkat pada `MainActivity`; komentar pada pengambilan view, listener, dan log siklus hidup. |
| NFR-05 | Tidak ada teks atau warna hard-coded di layout XML. |
| NFR-06 | Tidak ada elemen terpotong/tumpang tindih di layar ponsel potret maupun lanskap. |
| NFR-07 | `contentDescription` untuk `ImageView` penting (aksesibilitas dasar). |
| NFR-08 | Folder `__MACOSX/` tidak diimpor/di-commit; hanya 11 PNG asli yang dipakai. |
| NFR-09 | Tidak ada kredensial/rahasia dalam proyek. |
| NFR-10 | **Integritas akademik:** kode dikerjakan sendiri dan dipahami pembuat; AI tidak dipakai untuk menulis kode (PDF H.4). |

---

## 7. Kriteria Selesai (Definition of Done)

- [ ] Aplikasi terbuka tanpa crash di emulator/perangkat API 24+.
- [ ] Foto profil, nama, NIM milik sendiri tampil di bagian atas.
- [ ] MrPotato tampil lengkap saat pertama dibuka.
- [ ] 10 CheckBox berfungsi toggle berulang kali, dengan Toast dan `Log.d`.
- [ ] `GONE`/`INVISIBLE` dipilih dan dijelaskan di laporan.
- [ ] `strings.xml`, `colors.xml`, `dimens.xml`, dan style terpakai; tanpa hard-code.
- [ ] Tampilan rapi di potret dan lanskap.
- [ ] Javadoc, komentar, dan penamaan Java sesuai konvensi.
- [ ] Repo GitHub publik bernama sesuai format, ≥8 commit, `.gitignore` benar.
- [ ] Laporan PDF berisi Bab 1, 2, 3, 5, Daftar Pustaka, Lampiran (sesuai PDF; lihat Q4).
- [ ] Tautan repo dan video dapat dibuka sebelum pengumpulan.
- [ ] Video demo 1–2 menit menampilkan toggle CheckBox.
- [ ] Pernyataan orisinalitas ditandatangani.

---

## 8. Risiko dan Kendala

| Risiko | Dampak | Mitigasi |
|---|---|---|
| AI dipakai untuk kode | Pelanggaran integritas (PDF H.4) | Master menulis/memahami kode sendiri; Arona hanya mendampingi konsep & review |
| Identitas bukan milik sendiri | **Nilai auto E / 0** (PDF I) | Isi data diri sendiri sebelum implementasi |
| Aplikasi crash saat dibuka | Pengurangan nilai | Uji install dasar sebelum fitur lanjutan |
| Tautan repo/PDF tidak dapat dibuka | Dianggap tidak mengumpulkan | Cek tautan sebelum upload |
| Urutan tumpukan salah | Character tampak tidak utuh | Validasi visual di emulator, sesuaikan di XML |
| File `__MACOSX` ter-commit | Repo kotor | `.gitignore` + tidak menyalin folder tersebut |

---

## 9. Pertanyaan Terbuka

| ID | Pertanyaan | Dampak |
|---|---|---|
| Q1 | Nama lengkap, NIM, kelas, dan foto profil milik Master yang mana? | FR-01, tema warna, nama repo/file laporan |
| Q2 | Pilih `GONE` atau `INVISIBLE`? (Arona menyarankan `GONE`) | FR-08 + penjelasan Bab 3 |
| Q3 | Tombol bonus Tampilkan Semua / Sembunyikan Semua diikutsertakan atau tidak? | FR-13, +5 nilai |
| Q4 | PDF laporan menuliskan Bab 1, 2, 3, lalu langsung Bab 5 — apakah Bab 4 memang sengaja dilewati? | Struktur laporan |
| Q5 | `targetSdk` dan `compileSdk` serta versi Java/Gradle yang dipakai? | Konfigurasi Gradle (PDF hanya menentukan minSdk 24) |
| Q6 | Urutan tumpukan final disetujui atau perlu diubah setelah dilihat di emulator? | FR-02, Bab 2 laporan |

---

## 10. Pemetaan ke Rubric (Tabel 4 PDF)

| Aspek | Bobot | Requirement terkait |
|---|---|---|
| Proyek, struktur, repositori | 10 | FR-12, NFR-01 |
| Desain layout | 20 | FR-02, FR-10 |
| Fungsi CheckBox | 25 | FR-03, FR-04, FR-05, FR-08 |
| Identitas | 5 | FR-01 |
| Umpan balik & siklus hidup | 10 | FR-06, FR-07 |
| Resource | 10 | FR-09 |
| Kualitas kode | 5 | FR-11 |
| Laporan, pengujian, video | 15 | FR-12 |
| **Total** | **100** | |
| Bonus | +5 | FR-13 |
