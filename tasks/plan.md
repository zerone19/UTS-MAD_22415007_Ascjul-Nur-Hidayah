# Implementation Plan: MrPotato

Source spec: `docs/PRD.md` (V1) dan `docs/MVP.md` (V1)
Status: **Draft — menunggu review Master sebelum implementasi**

> Rencana ini hanya planning. Belum ada kode yang ditulis, build dijalankan, atau test dieksekusi.

## Overview

Membangun aplikasi Android native Java satu Activity yang merakit Mr. Potato dari 11 PNG dan menyediakan 10 CheckBox toggle dengan Toast/Log.d, lalu mengemasnya sebagai repo GitHub + laporan PDF + video demo sesuai UTS MAD.

---

## Architecture Decisions

1. **Java, satu `MainActivity`, minSdk 24** — ketentuan eksplisit PDF bagian C. Tidak ada Compose/Kotlin/library tambahan.
2. **`FrameLayout` untuk menumpuk ImageView** — semua PNG 367×428, overlay otomatis pas; `body` paling belakang.
3. **Root `LinearLayout` horizontal + nested identitas + `FrameLayout` karakter + panel CheckBox** — mengikuti Tabel 2 PDF; `layout_weight` dan `gravity` dipakai agar adaptif.
4. **Satu helper `bindToggle(CheckBox, ImageView, String)`** — menghindari 10 listener identik tanpa mengorbankan keterbacaan; tetap memakai `setOnCheckedChangeListener` sesuai PDF.
5. **`GONE` untuk menyembunyikan** (rekomendasi) — di `FrameLayout` hasil visual sama dengan `INVISIBLE`, tetapi `GONE` juga menghapus view dari layout/hit-testing; alasan ini ditulis di Bab 3 laporan. Keputusan final menunggu Master (PRD Q2).
6. **Resource terpusat** — `strings.xml`, `colors.xml`, `dimens.xml`, minimal satu `style`; tutup celah hard-code.
7. **Integritas akademik dijaga** — Master yang menulis/memahami kode; Arona mendampingi konsep, review, dan dokumentasi saja (PDF H.4).

---

## Dependency Graph

```
Task 1 (proyek + .gitignore)
   │
   ├── Task 2 (aset 11 PNG)
   │       │
   │       └── Task 4 (FrameLayout + imgBody)
   │                 │
   │                 └── Task 5 (satu CheckBox + Toast + Log.d)  ← vertical slice pertama
   │                           │
   │                           └── Task 6 (10 CheckBox + initial state)
   │
   └── Task 3 (resource.xml + style)
           │
           └── Task 7 (layout adaptif + contentDescription)

Task 5 → Task 8 (log siklus hidup + Javadoc + komentar)
Task 6 + Task 7 + Task 8 → Task 9 (repo & commit ≥8)
Task 9 → Task 10 (laporan PDF + video + pernyataan)
Task 10 → Task 11 (bonus: Tampilkan/Sembunyikan Semua)
```

---

## Task List

### Phase 1 — Foundation

- [ ] **Task 1: Inisialisasi proyek Android Studio `MrPotato`**
  - Acceptance: proyek Java, satu `MainActivity`, minSdk 24, `MainActivity` kosong bisa dijalankan tanpa crash; `.gitignore` memuat `build/`, `.gradle/`, `.idea/`, `local.properties`.
  - Verify: `./gradlew assembleDebug` (atau Run dari Android Studio); `git status` tidak menampilkan folder build.
  - Dependencies: None
  - Files: `settings.gradle`, `build.gradle`, `app/build.gradle`, `AndroidManifest.xml`, `.gitignore`
  - Scope: M

- [ ] **Task 2: Impor 11 aset PNG**
  - Acceptance: 11 PNG (`body`, `arms`, `ears`, `eyes`, `eyebrows`, `glasses`, `hat`, `mouth`, `mustache`, `nose`, `shoes`) ada di `res/drawable/`; `__MACOSX/` tidak disalin; nama file huruf kecil.
  - Verify: `ls app/src/main/res/drawable | wc -l` = 11; build sukses tanpa `duplicate resource`.
  - Dependencies: Task 1
  - Files: `app/src/main/res/drawable/*.png`
  - Scope: S

- [ ] **Task 3: Siapkan resource dasar**
  - Acceptance: `strings.xml` berisi label 10 bagian + pesan Toast; `colors.xml` berisi palet dari NIM (Q1); `dimens.xml` berisi ukuran foto/teks/spacing; minimal satu `style` didefinisikan.
  - Verify: tidak ada hard-code teks/warna saat Task 4–5 dikerjakan; build sukses.
  - Dependencies: Task 1 (Q1 harus terjawab)
  - Files: `res/values/strings.xml`, `colors.xml`, `dimens.xml`, `styles.xml`
  - Scope: S

### Checkpoint: Foundation
- [ ] Proyek build sukses, aset lengkap, resource siap.
- [ ] Review Master: data diri & tema warna sudah diputuskan.

---

### Phase 2 — Core Vertical Slice

- [ ] **Task 4: Susun layout identitas + `FrameLayout` karakter**
  - Acceptance: `imgProfil`, `tvNama`, `tvNim` tampil; `imgBody` tampil; 10 ImageView overlay berada di dalam `frameMrPotato` dengan urutan usulan PRD §5.3; `layout_weight`/`gravity` terpakai.
  - Verify: Run di emulator → karakter tampak utuh, identitas terbaca.
  - Dependencies: Task 2, Task 3
  - Files: `res/layout/activity_main.xml`
  - Scope: M

- [ ] **Task 5: Vertical slice — `cbHat` → `imgHat` + Toast + `Log.d`**
  - Acceptance: centang topi tampil, uncheck topi hilang, Toast sesuai, Logcat mencatat; state awal tercentang.
  - Verify: manual toggle 3× di emulator; baca Logcat.
  - Dependencies: Task 4
  - Files: `MainActivity.java`
  - Scope: S

### Checkpoint: Vertical Slice
- [ ] Alur pengguna lengkap satu CheckBox bekerja end-to-end.
- [ ] Review Master sebelum menggandakan ke 9 CheckBox sisanya.

---

### Phase 3 — Lengkapi Fitur Inti

- [ ] **Task 6: 10 CheckBox + kondisi awal + visibilitas konsisten**
  - Acceptance: semua bagian mengikuti pola Task 5; semua CheckBox tercentang saat `onCreate`; toggle berulang tidak crash; `GONE`/`INVISIBLE` sesuai keputusan Q2.
  - Verify: checklist 10 bagian di emulator + Logcat.
  - Dependencies: Task 5
  - Files: `activity_main.xml`, `MainActivity.java`
  - Scope: M

- [ ] **Task 7: Layout adaptif & aksesibilitas dasar**
  - Acceptance: potret & lanskap tanpa terpotong; urutan tumpukan divalidasi visual; `contentDescription` pada ImageView penting.
  - Verify: rotasi emulator/perangkat; screenshot kedua orientasi.
  - Dependencies: Task 4
  - Files: `activity_main.xml`, `strings.xml`
  - Scope: S

- [ ] **Task 8: Log siklus hidup, Javadoc, komentar, kerapian kode**
  - Acceptance: `Log.d` di `onCreate`–`onDestroy`; Javadoc `MainActivity`; komentar pada view binding, listener, lifecycle; helper toggle menghindari duplikasi tanpa alasan.
  - Verify: baca Logcat saat rotate/back/home; review kode dengan PRD FR-11.
  - Dependencies: Task 5
  - Files: `MainActivity.java`
  - Scope: S

### Checkpoint: Core Complete
- [ ] Seluruh rubric inti 100 poin secara fungsional terpenuhi.
- [ ] Tidak ada crash, tidak ada hard-code.

---

### Phase 4 — Packaging & Documentation

- [ ] **Task 9: Repository GitHub & commit bertahap**
  - Acceptance: repo publik `UTS-MAD_NIM_NamaLengkap`; ≥8 commit bertahap; `.gitignore` benar; hash commit terakhir dicatat.
  - Verify: buka URL repo di browser; `git log --oneline` ≥8 baris; `git ls-files` tidak memuat build artifact.
  - Dependencies: Task 6, 7, 8
  - Files: repo root, `.gitignore`
  - Scope: M

- [ ] **Task 10: Laporan PDF + video demo + pernyataan orisinalitas**
  - Acceptance: `Laporan_UTS-MAD_NIM_NamaLengkap.pdf` berisi sampul (link repo + hash commit), Bab 1–3, Bab 5, Daftar Pustaka, Lampiran; video 1–2 menit toggle CheckBox; pernyataan ditandatangani; semua tautan dibuka sebelum upload.
  - Verify: buka PDF, klik tautan, putar video.
  - Dependencies: Task 9, Q4 terjawab
  - Files: laporan PDF, aset video, lampiran
  - Scope: M

### Checkpoint: Ready to Submit
- [ ] Semua tautan dapat dibuka.
- [ ] Integritas akademik terpenuhi.

---

### Phase 5 — Bonus (Setelah MVP Stabil)

- [ ] **Task 11: Tombol Tampilkan Semua / Sembunyikan Semua**
  - Acceptance: kedua tombol menyinkronkan 10 CheckBox + visibilitas; state konsisten setelah toggle manual.
  - Verify: uji kombinasi: hide all → centang satu → show all → hide all.
  - Dependencies: Task 10
  - Files: `activity_main.xml`, `strings.xml`, `MainActivity.java`
  - Scope: S

---

## Rencana Commit (minimal 8)

| # | Commit | Isi |
|---|---|---|
| 1 | `chore: init Android project MrPotato` | struktur proyek + `.gitignore` |
| 2 | `feat: import MrPotato PNG assets` | 11 PNG |
| 3 | `feat: add string, color, dimens, and style resources` | Task 3 |
| 4 | `feat: build identity bar and stacked character layout` | Task 4 |
| 5 | `feat: wire cbHat toggle with Toast and Log.d` | Task 5 |
| 6 | `feat: complete ten body-part checkboxes` | Task 6 |
| 7 | `refactor: centralize toggle listener and add lifecycle logs` | Task 8 |
| 8 | `docs: add wireframe, view tree, mapping table, and report draft` | Task 10 |
| 9 (opsional) | `feat: add show all and hide all buttons` | Task 11 |

---

## Risks and Mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Data diri belum tersedia | Nama artefak & identitas salah | Q1 harus dijawab sebelum Task 3 |
| AI dipakai untuk kode | Pelanggaran UTS H.4 | Master menulis kode sendiri; Arona hanya mendampingi |
| Urutan tumpukan tidak sesuai visual | Character tampak cacat | Checkpoint Task 7 + screenshot |
| CheckBox tidak sinkron setelah bonus | Nilai bonus hilang | Bonus dikerjakan terakhir dengan uji kombinasi |
| Tautan repo/video mati | Dianggap tidak mengumpulkan | Verifikasi di Task 10 sebelum upload |
| `compileSdk`/`targetSdk` belum diputuskan | Konflik Gradle | Q5 dijawab di Task 1 |

## Open Questions
Lihat PRD §9 — Q1–Q6. Q1, Q2, Q4, Q5 bersifat blocking untuk Task 1–3 dan Task 10.
