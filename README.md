# ss_to_webp (Screenshot to WebP Converter)

## 概要  Overview
[JP] 
ブログ執筆の画像処理時間を劇的に短縮する、常駐型の自動化ツールです。
PrintScreenキーを押すだけで、クリップボード内の画像を自動で3種類のサイズにリサイズし、次世代画像形式「WebP」として一括保存します。

[EN]
A lightweight background utility for bloggers to automate image processing.
By simply pressing the `PrintScreen` key, it resizes clipboard images into 3 different sizes and saves them instantly in the modern WebP format.

## 特徴  Features
- Instant Processing PrintScreenキー一発で全自動保存。
- Auto-Resizing ブログに最適な 1200px  800px  オリジナル の3サイズを生成。
- SEO Optimized Googleが推奨する WebP 形式を採用し、サイトの表示速度向上に貢献。
- High Quality PillowのLANCZOSフィルタを使用し、高品質な縮小を実現。

## 使い方  How to Use
1. Pythonをインストールし、必要なライブラリをセットアップします。
   `pip install Pillow pynput`
2. `ss_to_webp.pyw` を実行します。
3. ブログに使いたい画面で `PrintScreen` を押します。
4. デスクトップの `ScreenShot_dev` フォルダに最適化された画像が生成されます。

## 動作環境  Requirements
- Windows (Tested)
- Python 3.x
- Libraries `Pillow`, `pynput`

## ライセンス  License
MIT License - Feel free to use and customize!

---
Developed by Eishi Giken (Ask-Asuka Tech) [ask-asuka-tech.tech](httpsask-asuka-tech.tech)