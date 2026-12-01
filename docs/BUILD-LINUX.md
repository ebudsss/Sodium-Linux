# Build Sodium untuk Linux

Versi Linux dibangun dari sumber yang sama dengan versi Windows
(Tauri 2 + webview bawaan OS: WebView2 di Windows, WebKitGTK di
Linux). Semua fitur inti jalan: katalog layanan, multi-akun,
"Hidup bareng" (eviction webview), split view, panel unduhan,
panel notifikasi, adblock YouTube, ekspor/impor config, dan kunci
aplikasi PIN.

## Prasyarat

| Kebutuhan | Versi |
|---|---|
| Rust | stable (>= 1.80) |
| Node.js | 20+ |
| WebKitGTK | 4.1 (dev headers) |
| GTK 3 | dev headers |
| libayatana-appindicator | dev headers (tray icon) |

Arch / CachyOS:

```bash
sudo pacman -S --needed base-devel rust nodejs npm webkit2gtk-4.1 \
  gtk3 libayatana-appindicator librsvg patchelf xdg-utils
```

Debian / Ubuntu:

```bash
sudo apt install build-essential curl file libssl-dev \
  libwebkit2gtk-4.1-dev libgtk-3-dev libayatana-appindicator3-dev \
  librsvg2-dev patchelf xdg-utils
```

Fedora:

```bash
sudo dnf install @development-tools webkit2gtk4.1-devel gtk3-devel \
  libappindicator-gtk3-devel librsvg2-devel patchelf xdg-utils
```

## Build

```bash
npm install
python3 scripts/gen-icon.py   # app-icon.png (pengganti blok PowerShell di CI Windows)
npx tauri icon app-icon.png   # isi src-tauri/icons
npm run build                 # semua bundle yang bisa di host ini
```

Hasilnya di `src-tauri/target/release/bundle/`:

- `deb/Sodium_0.16.4_amd64.deb`
- `appimage/Sodium_0.16.4_amd64.AppImage`

Build satu jenis saja:

```bash
npm run build -- --bundles deb
```

Menjalankan langsung tanpa bundle:

```bash
npm run dev            # mode pengembangan
# atau
./src-tauri/target/release/sodium
```

## Yang berbeda dari versi Windows

Fitur yang bergantung pada API khusus Windows diganti dengan
padanannya, bukan dimatikan diam-diam:

| Fitur | Windows | Linux |
|---|---|---|
| Notifikasi dari halaman | WebView2 host messaging | WebKit script message handler (bridge yang sama) + `notify-send` untuk notifikasi desktop |
| Profil per layanan | folder WebView2 per layanan | `data_directory` WebKitGTK per layanan (cookie/localStorage terpisah) |
| Panel unduhan | observer `ICoreWebView2DownloadOperation` | sinyal `WebContext::download-started` + `Download::received-data` |
| Jeda / Lanjut unduhan | didukung | tidak didukung WebKitGTK (tombol tidak ditampilkan) |
| Buka file / folder | `ShellExecuteW` / `explorer /select` | `xdg-open` |
| Buka tautan eksternal | `explorer` | `xdg-open` |
| Auto-lock idle | `GetLastInputInfo` | belum ada (timer tetap jalan, idle selalu 0) |
| Drag divider split | `GetAsyncKeyState` | `XQueryPointer` (X11); di Wayland drag berakhir lewat batas waktu |
| Kunci Hello | Windows Hello | tidak tersedia (PIN tetap jalan) |
| Update dalam aplikasi | unduh + jalankan `.exe` | tombol mengarah ke halaman rilis (`.deb`/AppImage) |

## Catatan

- Kunci aplikasi di Linux memakai enkripsi berbasis PIN di dalam
  berkas kredensial (bukan DPAPI). Ini menjaga PIN tidak tersimpan
  sebagai teks biasa, tetapi bukan pengganti disk terenkripsi.
- Tray icon butuh host StatusNotifier/AppIndicator. Di desktop yang
  tidak menyediakannya, tray dilewati dan tombol tutup jendela
  benar-benar keluar dari aplikasi, supaya jendela tidak hilang.
