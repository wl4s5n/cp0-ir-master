# IR Master

**English** | [简体中文](README.zh-CN.md)

<p align="center">
  <img src="store/icon.png" alt="IR Master Icon" width="128" />
</p>

An all-in-one, framebuffer-native infrared remote and learner for **M5Stack CardputerZero** (Raspberry Pi CM0). No browser, no web server, no background daemon: draws 320×170 RGB565 straight to `/dev/fb0`, reads the on-board TCA8418 keyboard directly, and transmits/captures raw IR waveforms via `/dev/lirc0` and `/dev/lirc1`.

> **Attribution**: Derived from @RealOuO's [RealOuO/czirremote](https://github.com/RealOuO/czirremote) (v1.1.2, Apache-2.0). Retaining its native framebuffer core, Xiaomi IRDB client, stateful AC encoder, and GB2312 pinyin table, IR Master adds a complete UX redesign and new pairing, matching, and raw learning capabilities tailored to CardputerZero's 320×170 screen and physical keyboard.

---

## Screenshots

| 2×2 Scene Dashboard | My Remotes (Category Tabs + Room Tags) | Smart Pairing (Manual Multi-Key Pruning) |
|---|---|---|
| ![home](store/shots/01-home.png) | ![my-remotes](store/shots/02-my-remotes.png) | ![pairing](store/shots/03-pairing.png) |

| Split-Hand 3×3 Remote Layout | Quick Single-Key Learning & Override |
|---|---|
| ![remote](store/shots/04-remote.png) | ![quick-learn](store/shots/05-quick-learn.png) |

---

## Key Features (v1.0.0)

- **2×2 Scene Dashboard**: Consolidates low-frequency recent history into a unified **My Remotes** hub, with instant access via keys `4`–`7` (**My Remotes**, **Smart Pairing**, **Key-ID Match**, **IR Learning**) and `8` for all categories.
- **Smart Pairing (No Original Remote)**: Manual tap-to-emit pacing (no timed auto-skip mistakes) with step-back undo (`4`). Once power reacts, dynamically picks the highest-information-gain distinguishing keys (OK / Menu / Volume) to prune candidates down to the exact code set across all 13 categories.
- **Key-ID Match (Have Original Remote)**: Press your original power button once to scan local cached brands; on a miss, keeps the waveform for a 3-way fallback (Top-5 brands / Pick brand / Hand off to learning). Multi-set matches automatically run 2nd-stage distinguishing-key refinement (or switch to emit-test with key `5` if a key on the original remote is broken).
- **Lossless IR Learning & Per-Key Override**: Captures raw timings via `/dev/lirc1` MODE2 and replays directly via `/dev/lirc0` PULSE with zero lossy re-encoding:
  - **Record a Single Key**: Test-fire immediately, then save as a one-tap shortcut in My Remotes, **override any single misbehaving key on an existing online/learned remote**, or start a new full remote.
  - **Clone a Full Remote**: Category-guided learning with automatic capture retry on timeout.
- **Unified My Remotes**: Merges online, learned, and single-key shortcuts with dynamic category tabs, code-ID badges (`#231`), duplicate-save guard (overwrite / save-as-new / try-only), quick room-prefix renaming (`7`), and 3-second confirm delete (`8`).
- **Ergonomic Controls & Instant Search**: Always-visible top search bar on the category screen (preserving full categories while matching hot brands directly), TAB-free pinyin-initial filtering on the brand screen, split-hand 3×3 remote controls (`F/X/Z/C + Enter` cursor + `U/B/H/K/J` direct D-pad + `N`/`Y`/`I`/`V`), and category-adaptive footers across all 13 categories.
- **Fast & Offline-Ready**: In-memory waveform cache with direct `/dev/lirc0` PULSE writes; paired remotes work completely offline.

---

## Installation & Build

- **Hardware**: M5Stack CardputerZero (Pi CM0) with 320×170 display, TCA8418 keyboard, and `/dev/lirc0` + `/dev/lirc1`.
- **Runtime**: `python3 (>= 3.11)`, `python3-pil`, `python3-numpy`, `luajit`, `v4l-utils`, `openssl`, `fonts-noto-cjk`. Runs as a regular non-root user (`video`/`input` groups).

```sh
sudo dpkg -i cp0-ir-master_1.0.0_arm64.deb
export XDG_RUNTIME_DIR=/run/user/1000
systemctl --user restart APPLaunch
```

Appears in APPLaunch as **IR Master** (independent package `cp0-ir-master` with isolated directories `~/.config/cp0-ir-master/`, `~/.local/share/cp0-ir-master/`, and `~/.cache/cp0-ir-master/`).

### Build & Offline Tests

```sh
git clone https://github.com/wl4s5n/cp0-ir-master.git
cd cp0-ir-master
VERSION=1.0.0 bash packaging/build_deb.sh
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

---

## Keymap Quick Reference

| Keys | Lists / Home | Remote Screen |
|---|---|---|
| `4`–`8` | Bottom 5 actions (Home direct shortcuts) | Category-adaptive quick IR keys |
| `F` / `X` / `Z` / `C` | Move / page (`Z`/`C` switches category tabs in My Remotes) | Move grid cursor (no IR transmit) |
| `Enter` | Open / fire single-key shortcut | Emit selected grid key |
| `U` / `B` / `H` / `K` / `J` | Direct pinyin-initial filter on category & brand screens | Directly emit Up / Down / Left / Right / OK |
| `N` / `Y` / `I` / `V` | Direct pinyin-initial filter on category & brand screens | Directly emit Back / Custom 1 / 2 / 3 |
| `Tab` | Switch My Remotes tab / clear filter | Cycle backup code sets in group |
| `Esc` | Clear search / go back | Go back |
| `Backspace` | Delete search or rename character | Directly emit IR Back |

---

## Acknowledgements, Disclaimer & License

- Derived from @RealOuO's [RealOuO/czirremote](https://github.com/RealOuO/czirremote) (Apache-2.0); see [NOTICE](NOTICE) and [packaging/copyright](packaging/copyright).
- IRDB protocol knowledge (`miir.py`) referenced from [ysard/mi_remote_database](https://github.com/ysard/mi_remote_database) (AGPL-3.0; **no code copied**). The stateful AC encoder (`kkac.py`) is inherited from `RealOuO/czirremote` (originally ported from [halifox/android_xiaomi_ir_lab](https://github.com/halifox/android_xiaomi_ir_lab) and `libkksdk` notes).
- **Network & Data**: Connects to Xiaomi IRDB endpoints only when fetching code sets and checks connectivity via port 53 (`223.5.5.5` / `1.1.1.1`); **no personal data is uploaded**. Online code lookups depend on a third-party service and are not guaranteed indefinitely, while cached and locally learned remotes work offline permanently.
- **AC Coverage & Safety**: Stateful AC support varies by manufacturer protocol and may not cover every model or mode; AC checksum Lua scripts run locally in a restricted sandbox (no filesystem/network access, 5-second timeout).
- **Disclaimer**: Personal open-source project not affiliated with or endorsed by Xiaomi or M5Stack. No third-party IR code tables are bundled or redistributed; codes are fetched on demand by the user's device and cached locally for personal use with your own appliances only.
- License: [Apache License 2.0](LICENSE)
