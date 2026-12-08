# IR Master（红外大师）

[English](README.md) | **简体中文**

<p align="center">
  <img src="store/icon.png" alt="IR Master Icon" width="128" />
</p>

专为 **M5Stack CardputerZero**（树莓派 CM0 核心）打造的原生全能红外遥控器。不跑浏览器、不启 Web 服务、无后台常驻：直接往 `/dev/fb0` 绘制 320×170 RGB565 界面，直读板载 TCA8418 物理键盘，通过 `/dev/lirc0` 发射、`/dev/lirc1` 接收原始红外波形。

> **开源致谢与衍生说明**：本项目基于 @RealOuO 的 [RealOuO/czirremote](https://github.com/RealOuO/czirremote)（v1.1.2，Apache-2.0）进行深度二次开发与重构。在保留原版原生帧缓冲绘制、小米码库解包、空调状态帧编码及拼音首字母表的基础上，结合小屏无触屏与物理键盘的真实操作习惯，全新重写了主界面与遥控交互，并新增了智能配对、按键识码、红外学习（录单键/单键补录/录整套）以及「我的遥控器」统一管理等核心模块。

---

## 界面一览

| 2×2 场景主界面 | 我的遥控器（分类 Tab + 房间名） | 智能配对（手动点按 + 多键精筛） |
|---|---|---|
| ![home](store/shots/01-home.png) | ![my-remotes](store/shots/02-my-remotes.png) | ![pairing](store/shots/03-pairing.png) |

| 双手分区居中遥控面板 | 随手录单键（快捷键 / 补录 / 新建） |
|---|---|
| ![remote](store/shots/04-remote.png) | ![quick-learn](store/shots/05-quick-learn.png) |

---

## 核心功能（v1.0.0）

- **2×2 场景主界面**：将使用频率较低的「最近使用」整合进「我的遥控器」，首页围绕“手头有没有原遥控器”排布四大核心入口：`4 我的遥控器` / `5 智能配对` / `6 按键识码` / `7 红外学习`，`8` 进入全部类目。
- **智能配对（无原遥控器）**：采用**手动点按试码**，按一下发一次，看清电器反应再选「有响应 / 无响应」，不搞定时自动乱跳，支持 `4 上一步` 撤回；电源试通后自动挑出确认/菜单/音量等区分度最高的按键逐轮筛出唯一码表，覆盖 13 大品类。
- **按键识码（有原遥控器）**：对准机器按一次原遥控器电源键，优先秒扫本地缓存；未命中时保留波形不用重按，直接选「扫热门前 5 / 指定品牌 / 带入电源键转学习」；命中多套组时自动引导再按原遥控器 1~2 个区分键精准锁定（原键失灵可按 `5` 切回发射测试）。
- **红外学习与单键补录**：通过 `/dev/lirc1` MODE2 原样采集、`/dev/lirc0` PULSE 原样回放，不做有损重编码：
  - **录单个键**：录完当场按 `5` 试发验证，之后存为「快捷单键」（列表里点一下直接发），或**补录替换已有在线/自学遥控器的单个键**（解决在线码库个别键不好使），或以此新建整套自学遥控器；
  - **录整套遥控器**：按家电类目逐键引导克隆，收码超时自动续听不卡死。
- **我的遥控器统一管理**：在线配好的、整机自学的、快捷单键全部集中管理；顶部按实际设备动态生成类目 Tab（`全部 | 电视 | 空调 | 单键 …`）；右侧带码库短编号（如 `#231`）一眼区分同名设备；同码原地更新、同品牌冲突弹窗防重复；按 `7` 随时打房间前缀（客厅/卧室/书房/办公室等），按 `8` 二次确认防误删。
- **双手分区遥控与免切换搜索**：
  - 结合手部操作习惯改为居中 3×3 九宫格：左手 `F/X/Z/C + Enter` 独立移动光标与选定，右手 `U/B/H/K` 直发上下左右、`J` 发确认、`N` 发返回、`Y/I/V` 为 3 个自定义键；覆盖 13 大品类的专属底栏 `4~8`，自动消除网格与底栏重复。
  - **类目页顶部常驻搜索栏**（保留完整类目，直接打字同时搜类目和热门品牌直达配对）+ **品牌页免 `TAB` 直接简拼筛选**。
- **离线可用 & 毫秒发码**：配好的码表与波形本地缓存，断网照常遥控；发码直写 `/dev/lirc0` PULSE，静态页面极低 CPU 占用。

---

## 环境要求与安装

- **硬件**：M5Stack CardputerZero（Pi CM0），320×170 屏、TCA8418 键盘、板载 GPIO 红外收发（`/dev/lirc0`、`/dev/lirc1`）。
- **依赖**：`python3 (>= 3.11)`、`python3-pil`、`python3-numpy`、`luajit`、`v4l-utils`、`openssl`、`fonts-noto-cjk`。
- **无需 root**：以普通桌面用户运行（`video` / `input` 组直接访问帧缓冲、键盘和 LIRC）。

### 安装 `.deb` 包

```sh
sudo dpkg -i cp0-ir-master_1.0.0_arm64.deb
export XDG_RUNTIME_DIR=/run/user/1000
systemctl --user restart APPLaunch
```

安装完成后在 APPLaunch 启动器中显示为 **IR Master**（独立包名 `cp0-ir-master`，独立配置、数据与缓存目录 `~/.config/cp0-ir-master/`、`~/.local/share/cp0-ir-master/`、`~/.cache/cp0-ir-master/`，可与原版共存互不冲突）。

### 从源码构建与测试

```sh
git clone https://github.com/wl4s5n/cp0-ir-master.git
cd cp0-ir-master
VERSION=1.0.0 bash packaging/build_deb.sh
# -> build/cp0-ir-master_1.0.0_arm64.deb
```

离线运行单元测试（不依赖真机硬件，共 53 项测试）：

```sh
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

---

## 常用键位速查

| 按键 | 列表 / 主界面 | 遥控面板 |
|---|---|---|
| `4` ~ `8` | 对应屏幕底部 5 个操作按钮（主界面直达四大入口与全类目） | 对应当前品类的 5 个快捷红外键（如电源/音量/静音/菜单） |
| `F` / `X` / `Z` / `C` | 上下移动 / 翻页（我的遥控器 `Z/C` 切分类 Tab） | 移动网格光标（不直接发红外） |
| `Enter` | 确认进入 / 发射快捷单键 | 发送光标当前选中的按键 |
| `U` / `B` / `H` / `K` / `J` | 类目页/品牌页直接输入简拼筛选 | 直接发射红外上 / 下 / 左 / 右 / 确认（不移光标） |
| `N` / `Y` / `I` / `V` | 类目页/品牌页直接输入简拼筛选 | 直接发射返回 / 自定义 1 / 2 / 3 |
| `Tab` | 我的遥控器切换分类 Tab / 搜索页清空关键词 | 切换同组备用码表 |
| `Esc` | 清空搜索词 / 返回上一级 | 返回上一级 |
| `Backspace` | 搜索或改名时删除字符 | 直接发射红外「返回」键 |

---

## 致谢、免责与开源协议

- 本项目基于 @RealOuO 的 [RealOuO/czirremote](https://github.com/RealOuO/czirremote)（Apache License 2.0）二次开发，详见 [NOTICE](NOTICE) 与 [packaging/copyright](packaging/copyright)。
- 红外码库通信协议与波形容器格式（`miir.py`）参考自 [ysard/mi_remote_database](https://github.com/ysard/mi_remote_database)（AGPL-3.0，**未拷贝其代码**，仅使用公开协议知识）；空调状态帧编码（`kkac.py`）沿用自原版 `RealOuO/czirremote`（其算法移植自 [halifox/android_xiaomi_ir_lab](https://github.com/halifox/android_xiaomi_ir_lab) 及 `libkksdk` 协议资料）。
- **联网与数据说明**：仅在配对/拉取码表时连接小米码库接口，并使用 `223.5.5.5` / `1.1.1.1` 53 端口探测网络连通性，**不上传任何个人数据**。在线码库依赖第三方接口，不保证长期可用；已配对缓存及本地学习的遥控器离线永久可用。
- **空调边界与安全说明**：空调状态型码表受各品牌协议差异影响，不保证覆盖全部机型与档位；部分空调校验脚本按原协议在本机受限环境（无文件与网络权限、5 秒超时）执行。
- **免责声明**：本软件为个人开源项目，与小米（Xiaomi）、M5Stack 官方均无隶属、合作或背书关系。本仓库及安装包**不内置、不分发**任何第三方码库数据；在线码表仅在用户主动配对时由设备自行获取并缓存在本地，版权归各自权利人所有，请仅用于合法控制你自己的设备。
- 许可证：[Apache License 2.0](LICENSE)
