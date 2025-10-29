#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🔍 FIND MISSING TEST IMAGE NAMES
================================================================================
Script để tìm tên các file ảnh thiếu của test dataset
Chạy trên Google Colab để lấy tên file từ Test-yolo/train.txt

Author: AI Assistant
Date: 2024
"""

import os

def find_missing_test_image_names(missing_lines, test_txt_path):
    """
    Tìm tên file ảnh tương ứng với các line_number bị thiếu
    
    Args:
        missing_lines (list): Danh sách line_number bị thiếu
        test_txt_path (str): Đường dẫn đến file Test-yolo/train.txt
    
    Returns:
        list: Danh sách tuple (line_number, image_filename)
    """
    print("🔍 FIND MISSING TEST IMAGE NAMES")
    print("=" * 80)
    print(f"📄 Test txt file: {test_txt_path}")
    print(f"🔢 Missing lines: {missing_lines}")
    print("=" * 80)
    
    # Kiểm tra file có tồn tại không
    if not os.path.exists(test_txt_path):
        print(f"❌ File không tồn tại: {test_txt_path}")
        return []
    
    # Đọc file train.txt và tìm tên ảnh tương ứng
    print("📖 Đang đọc file Test-yolo/train.txt...")
    image_names = []
    
    try:
        with open(test_txt_path, 'r') as f:
            for i, line in enumerate(f, 1):
                if i in missing_lines:
                    # Extract filename from the server path format
                    full_path = line.strip()
                    image_filename = os.path.basename(full_path)
                    image_names.append((i, image_filename))
                    print(f"   Line {i}: {image_filename}")
        
        print(f"\n✅ Tìm thấy {len(image_names)} tên file ảnh")
        
    except Exception as e:
        print(f"❌ Lỗi đọc file: {e}")
        return []
    
    return image_names

def main():
    """Hàm chính"""
    # Danh sách line_number bị thiếu (từ kết quả check_missing_test_images.py)
    missing_lines = [258, 260, 267, 273, 277, 356, 499, 668, 1617]
    
    # Đường dẫn file train.txt trên Google Colab
    test_txt_path = "/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Test-yolo/train.txt"
    
    print("🔍 TÌM TÊN CÁC FILE ẢNH THIẾU - TEST DATASET")
    print("=" * 80)
    print(f"📋 Missing lines: {missing_lines}")
    print(f"📄 Test txt path: {test_txt_path}")
    print("=" * 80)
    
    # Tìm tên file ảnh
    image_names = find_missing_test_image_names(missing_lines, test_txt_path)
    
    if image_names:
        print(f"\n📋 TÊN ẢNH BỊ THIẾU:")
        print("-" * 50)
        for i, (line_num, img_name) in enumerate(image_names, 1):
            print(f"{i:2d}. Line {line_num}: {img_name}")
        print("-" * 50)
        print(f"📊 Tổng cộng: {len(image_names)} ảnh bị thiếu")
        
        print(f"\n💾 DỮ LIỆU ĐỂ BỔ SUNG:")
        print("-" * 50)
        print("missing_test_image_data = [")
        for line_num, img_name in image_names:
            print(f"    ({line_num}, '{img_name}'),")
        print("]")
        print("-" * 50)
        
    else:
        print("❌ Không tìm thấy tên file ảnh nào")
    
    print("=" * 80)
    print("✅ HOÀN THÀNH TÌM TÊN FILE ẢNH THIẾU!")
    print("=" * 80)

if __name__ == "__main__":
    main()
