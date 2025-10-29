#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🖼️ ADD JPG SUFFIX TO NAME_CONVERTED
================================================================================
Script thêm hậu tố .jpg vào cột name_converted cho cả 2 file normalized

Author: AI Assistant
Date: 2024
"""

import pandas as pd
import os

def add_jpg_suffix(input_file, output_file):
    """Thêm hậu tố .jpg vào cột name_converted"""
    print(f"📖 Đang đọc {input_file}...")
    
    try:
        df = pd.read_csv(input_file)
        print(f"✅ Đã load {len(df)} dòng")
        
        # Kiểm tra cột name_converted có tồn tại không
        if 'name_converted' not in df.columns:
            print(f"❌ Lỗi: Không tìm thấy cột 'name_converted' trong {input_file}")
            return False
        
        # Kiểm tra xem đã có .jpg chưa
        sample_names = df['name_converted'].head(5).tolist()
        print(f"📋 Tên ảnh trước khi thêm .jpg:")
        for name in sample_names:
            print(f"   {name}")
        
        # Thêm .jpg nếu chưa có
        print(f"🔄 Đang thêm hậu tố .jpg...")
        df['name_converted'] = df['name_converted'].apply(
            lambda x: x + '.jpg' if not x.endswith('.jpg') else x
        )
        
        # Kiểm tra kết quả
        sample_names_after = df['name_converted'].head(5).tolist()
        print(f"📋 Tên ảnh sau khi thêm .jpg:")
        for name in sample_names_after:
            print(f"   {name}")
        
        # Lưu file
        print(f"💾 Đang lưu {output_file}...")
        df.to_csv(output_file, index=False)
        
        print(f"✅ Đã thêm .jpg và lưu thành công!")
        return True
        
    except Exception as e:
        print(f"❌ Lỗi khi xử lý {input_file}: {e}")
        return False

def main():
    print("🚀 BẮT ĐẦU THÊM HẬU TỐ .JPG")
    print("=" * 80)
    
    # Đường dẫn file
    files_to_process = [
        ("Xử lý Annotation/5K/Label5K_normalized.csv", 
         "Xử lý Annotation/5K/Label5K_normalized_with_jpg.csv"),
        ("Xử lý Annotation/3K/Label3K_normalized.csv", 
         "Xử lý Annotation/3K/Label3K_normalized_with_jpg.csv")
    ]
    
    success_count = 0
    
    for input_file, output_file in files_to_process:
        print(f"\n📊 XỬ LÝ: {os.path.basename(input_file)}")
        print("-" * 50)
        
        if os.path.exists(input_file):
            success = add_jpg_suffix(input_file, output_file)
            if success:
                success_count += 1
                print(f"✅ Thành công: {os.path.basename(output_file)}")
            else:
                print(f"❌ Thất bại: {os.path.basename(input_file)}")
        else:
            print(f"❌ File không tồn tại: {input_file}")
    
    print("\n" + "=" * 80)
    print(f"🎉 HOÀN THÀNH! Đã xử lý thành công {success_count}/{len(files_to_process)} file")
    
    if success_count > 0:
        print("\n📁 Files đã tạo:")
        for _, output_file in files_to_process:
            if os.path.exists(output_file):
                print(f"   ✅ {output_file}")

if __name__ == "__main__":
    main()


