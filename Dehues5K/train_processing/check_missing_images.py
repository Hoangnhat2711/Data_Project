#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script kiểm tra file Train_ImageCaptioning.csv có đủ 4000 ảnh không
Kiểm tra line_number có đủ từ 1-4000 không
"""

import pandas as pd
import os

def check_missing_images():
    """Kiểm tra ảnh bị thiếu trong Train_ImageCaptioning.csv"""
    
    print("=" * 80)
    print("🔍 KIỂM TRA ẢNH BỊ THIẾU TRONG TRAIN_IMAGECAPTIONING.CSV")
    print("=" * 80)
    print()
    
    csv_file = "Train_ImageCaptioning.csv"
    
    # Kiểm tra file tồn tại
    if not os.path.exists(csv_file):
        print(f"❌ File không tồn tại: {csv_file}")
        return False
    
    print(f"📖 Đọc file: {csv_file}")
    
    try:
        # Đọc CSV
        df = pd.read_csv(csv_file)
        print(f"✅ Đã đọc thành công: {len(df):,} dòng")
        print(f"📋 Số cột: {len(df.columns)}")
        print()
        
        # Kiểm tra cột line_number
        if 'line_number' not in df.columns:
            print("❌ Không tìm thấy cột 'line_number'")
            return False
        
        # Lấy danh sách line_number unique
        unique_lines = sorted(df['line_number'].unique())
        print(f"📊 Số line_number unique: {len(unique_lines):,}")
        print(f"📈 Phạm vi line_number: {min(unique_lines)} - {max(unique_lines)}")
        print()
        
        # Kiểm tra ảnh bị thiếu
        expected_lines = set(range(1, 4001))  # 1-4000
        actual_lines = set(unique_lines)
        missing_lines = expected_lines - actual_lines
        
        print("=" * 80)
        print("📊 KẾT QUẢ KIỂM TRA")
        print("=" * 80)
        
        if not missing_lines:
            print("✅ HOÀN HẢO! Tất cả 4000 ảnh đều có trong file")
            print(f"   📊 Tổng số ảnh: {len(unique_lines):,}")
            print(f"   📈 Phạm vi: {min(unique_lines)} - {max(unique_lines)}")
        else:
            print(f"⚠️  THIẾU {len(missing_lines)} ẢNH!")
            print(f"   📊 Có trong file: {len(unique_lines):,} ảnh")
            print(f"   📊 Thiếu: {len(missing_lines):,} ảnh")
            print(f"   📊 Tỷ lệ: {len(unique_lines)/4000*100:.2f}%")
            print()
            
            # Hiển thị ảnh bị thiếu
            missing_sorted = sorted(missing_lines)
            print("📋 Danh sách ảnh bị thiếu:")
            print("-" * 50)
            
            # Hiển thị theo nhóm để dễ đọc
            if len(missing_sorted) <= 50:
                # Nếu ít hơn 50, hiển thị tất cả
                for i, line_num in enumerate(missing_sorted, 1):
                    print(f"   {i:2d}. Line {line_num}")
            else:
                # Nếu nhiều hơn 50, hiển thị 20 đầu và 20 cuối
                print("   (Hiển thị 20 ảnh đầu tiên và 20 ảnh cuối cùng)")
                print()
                print("   📋 20 ảnh đầu tiên bị thiếu:")
                for i, line_num in enumerate(missing_sorted[:20], 1):
                    print(f"      {i:2d}. Line {line_num}")
                
                print()
                print("   📋 20 ảnh cuối cùng bị thiếu:")
                for i, line_num in enumerate(missing_sorted[-20:], len(missing_sorted)-19):
                    print(f"      {i:2d}. Line {line_num}")
                
                print()
                print(f"   ... và {len(missing_sorted)-40} ảnh khác")
        
        print()
        print("=" * 80)
        
        # Thống kê thêm
        print("📊 THỐNG KÊ CHI TIẾT")
        print("=" * 80)
        
        # Đếm số người theo line_number
        people_per_image = df.groupby('line_number').size()
        print(f"📈 Số người trung bình/ảnh: {people_per_image.mean():.2f}")
        print(f"📊 Số người min/ảnh: {people_per_image.min()}")
        print(f"📊 Số người max/ảnh: {people_per_image.max()}")
        
        # Ảnh có nhiều người nhất
        max_people = people_per_image.max()
        images_with_max_people = people_per_image[people_per_image == max_people].index.tolist()
        print(f"🏆 Ảnh có nhiều người nhất ({max_people} người): {len(images_with_max_people)} ảnh")
        if len(images_with_max_people) <= 10:
            print(f"   Line numbers: {images_with_max_people}")
        
        # Ảnh có ít người nhất
        min_people = people_per_image.min()
        images_with_min_people = people_per_image[people_per_image == min_people].index.tolist()
        print(f"📉 Ảnh có ít người nhất ({min_people} người): {len(images_with_min_people)} ảnh")
        if len(images_with_min_people) <= 10:
            print(f"   Line numbers: {images_with_min_people}")
        
        print("=" * 80)
        print("✅ HOÀN THÀNH KIỂM TRA!")
        print("=" * 80)
        
        return True
        
    except Exception as e:
        print(f"❌ Lỗi đọc file: {e}")
        return False

def main():
    """Hàm main"""
    print("🚀 Bắt đầu kiểm tra ảnh bị thiếu...")
    print()
    
    success = check_missing_images()
    
    if success:
        print()
        print("✅ Kiểm tra hoàn thành!")
    else:
        print()
        print("❌ Kiểm tra thất bại!")

if __name__ == "__main__":
    main()
