<div align="center">

<img src="renstek.svg" width="520" alt="Renstek" />

### 👋 Renstek — automation & software, made in Türkiye

Industrial automation tools and business software, built with **Rust**, **WebAssembly** and **TypeScript**.<br/>
Endüstriyel otomasyon araçları ve işletme yazılımları — **Rust**, **WebAssembly** ve **TypeScript** ile.

[![Rust](https://img.shields.io/badge/Rust-000000?style=for-the-badge&logo=rust&logoColor=white)](https://www.rust-lang.org/)
[![WebAssembly](https://img.shields.io/badge/WebAssembly-654FF0?style=for-the-badge&logo=webassembly&logoColor=white)](https://webassembly.org/)
[![Tauri](https://img.shields.io/badge/Tauri-24C8DB?style=for-the-badge&logo=tauri&logoColor=white)](https://tauri.app/)
[![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)](https://react.dev/)

**[🇬🇧 English](#-products)** · **[🇹🇷 Türkçe](#-ürünler)**

</div>

---

## 📦 Products

| | Product | What it is | Links |
|:-:|---|---|---|
| <img src="plcloud-logo.svg" width="40" /> | **Renstek PLCloud** | Web-based PLC engineering: portal, hardware catalog (S7-200 … S7-1500), ladder editor with drag and drop. Desktop app for Windows, macOS and Linux. *Beta.* | [▶ Open](https://tunagirit.github.io/plcloud/) · [Code](https://github.com/tunagirit/plcloud) · [Download](https://github.com/tunagirit/plcloud/releases) |
| <img src="plcloudsim-logo.svg" width="40" /> | **Renstek PLCloudSim** | Software PLC simulator written in **Rust**: an IEC 61131-3 Structured Text compiler and a virtual PLC with scan cycle, timers, counters and S7-200 memory. Runs as WebAssembly in the browser or natively. | [▶ Open](https://tunagirit.github.io/plcloudsim/) · [Code](https://github.com/tunagirit/plcloudsim) |
| 🏨 | **Renstek PMS** | Hotel management built around the floor plan: reservations, maintenance, housekeeping, rates and guests in one panel. | [▶ Live demo](https://tunagirit.github.io/Renstek-PMS/) · [Code](https://github.com/tunagirit/Renstek-PMS) |
| 🧾 | **Renstek POS** | Point-of-sale system for shops and restaurants. | *Coming soon* |

## 🦀 Why Rust

- **One compiler everywhere.** The PLCloudSim compiler and virtual PLC are one Rust codebase: the same code checks your program in the editor (WebAssembly) and runs it in the simulator, so they always agree.
- **Fast and predictable.** No garbage collector pauses in the PLC scan cycle; timers and counters behave the same on every machine.
- **Safe.** Memory safety without a runtime: the simulator can run untrusted programs without crashing.
- **Small desktop apps.** PLCloud's desktop app is built with Tauri (Rust), with the simulator built in.

```
PLCloud (TypeScript + React)  ──JSON-RPC──▶  PLCloudSim (Rust)
   portal · LAD editor                        ST compiler · virtual PLC
                                              ├─ WebAssembly (browser)
                                              └─ native (desktop / server)
```

---

## 📦 Ürünler

| | Ürün | Nedir | Bağlantılar |
|:-:|---|---|---|
| <img src="plcloud-logo.svg" width="40" /> | **Renstek PLCloud** | Web tabanlı PLC mühendislik platformu: portal, donanım kataloğu (S7-200 … S7-1500), sürükle-bırak ladder editörü. Windows, macOS ve Linux için masaüstü uygulaması. *Beta.* | [▶ Aç](https://tunagirit.github.io/plcloud/) · [Kod](https://github.com/tunagirit/plcloud) · [İndir](https://github.com/tunagirit/plcloud/releases) |
| <img src="plcloudsim-logo.svg" width="40" /> | **Renstek PLCloudSim** | **Rust** ile yazılmış yazılım PLC simülatörü: IEC 61131-3 Structured Text derleyicisi ve tarama döngüsü, zamanlayıcılar, sayıcılar ve S7-200 belleği olan sanal PLC. Tarayıcıda WebAssembly olarak ya da yerel çalışır. | [▶ Aç](https://tunagirit.github.io/plcloudsim/) · [Kod](https://github.com/tunagirit/plcloudsim) |
| 🏨 | **Renstek PMS** | Kat planı üzerine kurulu otel yönetimi: rezervasyon, bakım, kat hizmetleri, fiyatlar ve misafirler tek panelde. | [▶ Canlı demo](https://tunagirit.github.io/Renstek-PMS/) · [Kod](https://github.com/tunagirit/Renstek-PMS) |
| 🧾 | **Renstek POS** | Mağaza ve restoranlar için satış noktası (POS) sistemi. | *Yakında* |

## 🦀 Neden Rust

- **Her yerde tek derleyici.** PLCloudSim derleyicisi ve sanal PLC tek bir Rust kod tabanıdır: aynı kod programınızı editörde denetler (WebAssembly) ve simülatörde çalıştırır; ikisi hep aynı fikirdedir.
- **Hızlı ve öngörülebilir.** PLC tarama döngüsünde çöp toplayıcı duraklaması yok; zamanlayıcı ve sayıcılar her makinede aynı çalışır.
- **Güvenli.** Çalışma zamanı olmadan bellek güvenliği: simülatör çökmeden her programı çalıştırır.
- **Küçük masaüstü uygulamaları.** PLCloud masaüstü uygulaması Tauri (Rust) ile, simülatör içinde yerleşik olarak gelir.

---

<div align="center">

<img src="https://github-readme-stats.vercel.app/api?username=tunagirit&show_icons=true&hide_border=true&title_color=f07d19&icon_color=f07d19" height="150" alt="GitHub stats" />
<img src="https://github-readme-stats.vercel.app/api/top-langs/?username=tunagirit&layout=compact&hide_border=true&title_color=f07d19" height="150" alt="Top languages" />

**Renstek** · 🇹🇷 Made in Türkiye

</div>
