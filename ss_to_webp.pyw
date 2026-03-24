# -*- coding: utf-8 -*-
"""
Screenshot to WebP Converter (ss_to_webp)
Author: Eishi Giken (ask-asuka-tech.tech)
Description: Automatically resizes and converts screenshots to WebP format.
License: MIT
"""

import os
import datetime
import time
from PIL import Image, ImageGrab
from pynput import keyboard

# --- 設定：保存先 ---
# 実行したユーザーのデスクトップに自動で「ScreenShot_dev」フォルダを作成する
BASE_DIR = os.path.join(os.path.expanduser("~"), "Desktop", "ScreenShot_dev")

# 生成したいサイズ設定 { "フォルダ名": 横幅(px) }
TARGET_SIZES = {
    "original": None,
    "thumb": 1200,
    "article": 800
}

def prepare_folders():
    """実行時に必要なフォルダをすべて作成する"""
    for name in TARGET_SIZES.keys():
        path = os.path.join(BASE_DIR, name)
        if not os.path.exists(path):
            os.makedirs(path, exist_ok=True)
            print(f"Directory created: {path}")

def save_multi_screenshots():
    """クリップボードから画像を取得し、各サイズでWebP保存する"""
    # OSの書き込みラグを考慮し、わずかに待機
    time.sleep(0.3)
    
    try:
        img = ImageGrab.grabclipboard()
        
        # クリップボードの中身がImageオブジェクトであることを確認
        if isinstance(img, Image.Image):
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            
            for name, width in TARGET_SIZES.items():
                save_path = os.path.join(BASE_DIR, name, f"ss_{timestamp}_{name}.webp")
                
                # リサイズ処理（指定幅より大きい場合のみLANCZOSで縮小）
                if width and img.size[0] > width:
                    w_percent = (width / float(img.size[0]))
                    h_size = int((float(img.size[1]) * float(w_percent)))
                    resized_img = img.resize((width, h_size), Image.LANCZOS)
                    resized_img.save(save_path, "WEBP", quality=85)
                else:
                    img.save(save_path, "WEBP", quality=85)
                    
            print(f"Success! Saved 3 sizes at [{timestamp}]")
        else:
            print("Notice: No image found in clipboard.")
            
    except Exception as e:
        print(f"Error during processing: {e}")

def on_press(key):
    """キー入力を検知（PrintScreenキー）"""
    if key == keyboard.Key.print_screen:
        save_multi_screenshots()

def main():
    """メイン実行ループ"""
    prepare_folders()
    print("-" * 50)
    print(f"[Monitoring...] Target: {BASE_DIR}")
    print("Press 'PrintScreen' to save images as WebP.")
    print("To stop, press Ctrl+C in this window.")
    print("-" * 50)

    try:
        with keyboard.Listener(on_press=on_press) as listener:
            listener.join()
    except KeyboardInterrupt:
        print("\nStopping monitoring...")

if __name__ == "__main__":
    main()