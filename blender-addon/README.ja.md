# Almighty 3D Bridge（Blender 4.0〜4.3+ 対応 無料アドオン）

VTuber（VRM / VRChat）・インディーゲーム制作者・3Dプリントユーザー向けの MIT ライセンス無料 Blender アドオンです。外部ライブラリ不要で Blender 上でローカル動作します。

## 主な機能
- **ワンクリック3Dチェック（3Dビュー > Nパネル > Almighty 3D）**：選択メッシュの三角面数、非多様体エッジ（3Dプリントの穴・破面チェック）、孤立頂点、UVマップ数、未適用スケール、アーマチュアボーン数を一括診断。
- **ワンクリック書き出し**：モディファイア適用済みのバイナリ `.glb`（テクスチャ・アニメーション同梱）または 3Dプリント用 `.stl` をワンクリック出力。
- **ブラウザ完結3Dツール＆制作フローへのショートカット**：
  - [GLB Draco 軽量化](https://almighty.you/ja/glb-compressor)（アップロード不要・ブラウザ内圧縮）
  - [STL 修復ツール](https://almighty.you/ja/stl-repair)
  - [VRM 0.x / 1.0 変換](https://almighty.you/ja/vrm-version-converter)（VSeeFace・Warudo・VRChat・Unity対応）
  - [画像からVRM・リグ付き3Dキャラ作成](https://almighty.you/ja/image-to-vrm)（1体800円・見てから支払い／4体セット・10体セットは12か月有効／月額2体＋全ツール無制限プランあり）
  - [料金・パック一覧](https://almighty.you/ja/unlimited)

## インストール方法
1. [Releases](https://github.com/founden-bot/indie-3d-glb-draco-kit/releases/tag/v1.1.0-blender-addon) から `almighty-3d-bridge-v1.0.0.zip` をダウンロード。
2. Blender の **編集 > プリファレンス > アドオン**（Blender 4.2+ は **エクステンション > ディスクからインストール**）から ZIP を選択して有効化。
3. 3Dビューポートで `N` キーを押し、**Almighty 3D** タブを開きます。
