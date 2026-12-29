# Almighty 3D Bridge（Blender 4.0 - 4.3+ 免費開源外掛）

專為台灣與全球 VTuber（VRM / VRChat）、獨立遊戲開發者與 3D 列印創作者打造的 MIT 開源 Blender 外掛，無需安裝任何額外 Python 套件即可本機執行。

## 主要功能
- **一鍵 3D 模型健檢（3D 視窗 > N 側欄 > Almighty 3D）**：快速檢查三角面數、非流形邊（3D 列印破面檢測）、孤立頂點、UV 貼圖、未套用縮放與骨架數量（VRChat / Unity / Godot 相容性）。
- **一鍵乾淨匯出**：直接套用修改器並匯出二進位 `.glb`（含貼圖與動畫）或 3D 列印用 `.stl`。
- **快速連結免上傳瀏覽器 3D 工具與角色製作**：
  - [GLB Draco 壓縮](https://almighty.you/zh-tw/glb-compressor)（本機瀏覽器執行，不上傳檔案）
  - [STL 破面修復](https://almighty.you/zh-tw/stl-repair)
  - [VRM 0.x / 1.0 互轉](https://almighty.you/zh-tw/vrm-version-converter)（支援 VSeeFace、Warudo、VRChat、Unity）
  - [圖片轉 VRM 綁骨角色](https://almighty.you/zh-tw/image-to-vrm)（NT$160 先看 3D 再決定、4 入組 / 10 入組 12 個月有效、每月 2 角色＋全工具無限方案）
  - [方案與點數包總覽](https://almighty.you/zh-tw/unlimited)

## 安裝方式
1. 從 [Releases](https://github.com/founden-bot/indie-3d-glb-draco-kit/releases/tag/v1.1.0-blender-addon) 下載 `almighty-3d-bridge-v1.0.0.zip`。
2. 在 Blender 中開啟 **Edit > Preferences > Add-ons**（Blender 4.2+ 為 **Get Extensions > Install from Disk**），選取 ZIP 並啟用 **Almighty 3D Bridge**。
3. 在 3D 視窗按 `N` 開啟 **Almighty 3D** 面板即可使用。
