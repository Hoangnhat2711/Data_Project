#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script tìm tên ảnh bị thiếu trong train dataset
Chạy trên Google Colab
"""

import os

def find_missing_image_names():
    """Tìm tên ảnh bị thiếu"""
    
    print("🔍 TÌM TÊN ẢNH BỊ THIẾU")
    print("=" * 50)
    
    # Đường dẫn Google Colab
    train_txt_path = "/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Train-yolo/train.txt"
    
    # Danh sách line numbers bị thiếu
    missing_lines = [369, 420, 439, 443, 446, 474, 662, 1155, 1194, 1213, 
                    1216, 1219, 1220, 2107, 2144, 3829, 3830, 3833, 3834, 3874, 3908]
    
    print(f"📋 Tìm {len(missing_lines)} ảnh bị thiếu...")
    print()
    
    try:
        # Đọc file train.txt
        with open(train_txt_path, 'r') as f:
            lines = f.readlines()
        
        print(f"📖 Đã đọc {len(lines)} dòng từ train.txt")
        print()
        
        # Tìm tên ảnh bị thiếu
        print("📋 TÊN ẢNH BỊ THIẾU:")
        print("-" * 50)
        
        for i, line_num in enumerate(missing_lines, 1):
            if line_num <= len(lines):
                # Lấy đường dẫn từ train.txt (line_num - 1 vì index bắt đầu từ 0)
                full_path = lines[line_num - 1].strip()
                # Lấy tên file từ đường dẫn
                image_name = os.path.basename(full_path)
                print(f"{i:2d}. Line {line_num:4d}: {image_name}")
            else:
                print(f"{i:2d}. Line {line_num:4d}: ❌ Dòng không tồn tại")
        
        print("-" * 50)
        print(f"✅ Tìm thấy {len(missing_lines)} ảnh bị thiếu")
        
    except Exception as e:
        print(f"❌ Lỗi: {e}")

if __name__ == "__main__":
    find_missing_image_names()
