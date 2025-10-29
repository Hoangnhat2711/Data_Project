#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🔢 NORMALIZE MEAN AND STD
================================================================================
Script chia cột mean và std cho 255 để normalize về khoảng [0,1]

Author: AI Assistant
Date: 2024
"""

import pandas as pd
import os

def normalize_mean_std(input_file, output_file):
    """Normalize cột mean và std bằng cách chia cho 255"""
    print(f"📖 Đang đọc {input_file}...")
    
    try:
        df = pd.read_csv(input_file)
        print(f"✅ Đã load {len(df)} dòng")
        
        # Kiểm tra cột mean và std có tồn tại không
        if 'mean' not in df.columns or 'std' not in df.columns:
            print(f"❌ Lỗi: Không tìm thấy cột 'mean' hoặc 'std' trong {input_file}")
            return False
        
        # Lưu giá trị gốc để so sánh
        mean_original = df['mean'].copy()
        std_original = df['std'].copy()
        
        print(f"📊 Giá trị trước khi normalize:")
        print(f"   Mean - Min: {mean_original.min():.2f}, Max: {mean_original.max():.2f}")
        print(f"   Std - Min: {std_original.min():.2f}, Max: {std_original.max():.2f}")
        
        # Normalize bằng cách chia cho 255
        print(f"🔄 Đang normalize mean và std...")
        df['mean'] = df['mean'] / 255.0
        df['std'] = df['std'] / 255.0
        
        print(f"📊 Giá trị sau khi normalize:")
        print(f"   Mean - Min: {df['mean'].min():.4f}, Max: {df['mean'].max():.4f}")
        print(f"   Std - Min: {df['std'].min():.4f}, Max: {df['std'].max():.4f}")
        
        # Lưu file đã normalize
        print(f"💾 Đang lưu {output_file}...")
        df.to_csv(output_file, index=False)
        
        print(f"✅ Đã normalize và lưu thành công!")
        return True
        
    except Exception as e:
        print(f"❌ Lỗi khi xử lý {input_file}: {e}")
        return False

def main():
    print("🚀 BẮT ĐẦU NORMALIZE MEAN VÀ STD")
    print("=" * 80)
    
    # Đường dẫn file
    files_to_process = [
        ("Xử lý Annotation/5K/Label5K_sorted_by_annotation_id.csv", 
         "Xử lý Annotation/5K/Label5K_normalized.csv"),
        ("Xử lý Annotation/3K/Label3K_sorted_by_annotation_id.csv", 
         "Xử lý Annotation/3K/Label3K_normalized.csv")
    ]
    
    success_count = 0
    
    for input_file, output_file in files_to_process:
        print(f"\n📊 XỬ LÝ: {os.path.basename(input_file)}")
        print("-" * 50)
        
        if os.path.exists(input_file):
            success = normalize_mean_std(input_file, output_file)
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


