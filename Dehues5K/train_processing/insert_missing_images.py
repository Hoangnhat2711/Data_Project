#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script chèn các dòng thiếu vào Train_ImageCaptioning.csv
Thêm 21 ảnh bị thiếu với các thuộc tính để trống
"""

import pandas as pd
import os

def insert_missing_images():
    """Chèn các ảnh bị thiếu vào CSV"""
    
    print("=" * 80)
    print("🔧 CHÈN ẢNH BỊ THIẾU VÀO TRAIN_IMAGECAPTIONING.CSV")
    print("=" * 80)
    print()
    
    csv_file = "Train_ImageCaptioning.csv"
    backup_file = "Train_ImageCaptioning_backup.csv"
    
    # Kiểm tra file tồn tại
    if not os.path.exists(csv_file):
        print(f"❌ File không tồn tại: {csv_file}")
        return False
    
    # Tạo backup
    print(f"💾 Tạo backup: {backup_file}")
    import shutil
    shutil.copy2(csv_file, backup_file)
    print("✅ Backup thành công!")
    print()
    
    # Đọc CSV hiện tại
    print(f"📖 Đọc file: {csv_file}")
    df = pd.read_csv(csv_file)
    print(f"✅ Đã đọc: {len(df):,} dòng")
    print()
    
    # Danh sách ảnh bị thiếu
    missing_data = [
        (369, "train_D03_20250805155551_000849.jpg"),
        (420, "train_D03_20250806075348_000104.jpg"),
        (439, "train_D03_20250806075348_001158.jpg"),
        (443, "train_D03_20250806075348_001260.jpg"),
        (446, "train_D03_20250806075348_001367.jpg"),
        (474, "train_D03_20250806084422_001064.jpg"),
        (662, "train_D03_20250813162218_001020.jpg"),
        (1155, "train_D05_20250806093338_000655.jpg"),
        (1194, "train_D05_20250806111450_000173.jpg"),
        (1213, "train_D05_20250806111450_000824.jpg"),
        (1216, "train_D05_20250806111450_001168.jpg"),
        (1219, "train_D05_20250806111450_001423.jpg"),
        (1220, "train_D05_20250806111450_001437.jpg"),
        (2107, "train_D10_20250806043230_000641.jpg"),
        (2144, "train_D10_20250806052143_001283.jpg"),
        (3829, "train_D13_20250813035905_000216.jpg"),
        (3830, "train_D13_20250813035905_000237.jpg"),
        (3833, "train_D13_20250813035905_000281.jpg"),
        (3834, "train_D13_20250813035905_000337.jpg"),
        (3874, "train_D13_20250813044747_001234.jpg"),
        (3908, "train_D13_20250813071555_001331.jpg")
    ]
    
    print(f"🔧 Chèn {len(missing_data)} ảnh bị thiếu...")
    print()
    
    # Tạo dòng mới cho mỗi ảnh bị thiếu
    new_rows = []
    
    for line_number, image_filename in missing_data:
        # Tạo dòng mới với tất cả thuộc tính để trống
        new_row = {
            'line_number': line_number,
            'image_filename': image_filename,
            'width': None,
            'height': None,
            'person_id': None,
            'bbox_x1': None,
            'bbox_y1': None,
            'bbox_x2': None,
            'bbox_y2': None,
            'hat': None,
            'hat_type': None,
            'hat_color': None,
            'mask': None,
            'gloves': None,
            'shirt': None,
            'pants': None,
            'shoes': None,
            'pose': None,
            'activity': None
        }
        new_rows.append(new_row)
        print(f"   ✅ Thêm line {line_number}: {image_filename}")
    
    # Tạo DataFrame từ new_rows
    new_df = pd.DataFrame(new_rows)
    
    # Gộp với DataFrame gốc
    print()
    print("🔄 Gộp dữ liệu...")
    combined_df = pd.concat([df, new_df], ignore_index=True)
    
    # Sắp xếp theo line_number
    print("📊 Sắp xếp theo line_number...")
    combined_df = combined_df.sort_values('line_number').reset_index(drop=True)
    
    # Lưu file mới
    print("💾 Lưu file mới...")
    combined_df.to_csv(csv_file, index=False)
    
    # Thống kê
    print()
    print("=" * 80)
    print("📊 THỐNG KÊ SAU KHI CHÈN")
    print("=" * 80)
    print(f"📊 Tổng số dòng: {len(combined_df):,}")
    print(f"📊 Số ảnh unique: {combined_df['line_number'].nunique():,}")
    print(f"📊 Phạm vi line_number: {combined_df['line_number'].min()} - {combined_df['line_number'].max()}")
    print(f"📊 Dòng có dữ liệu: {len(combined_df[combined_df['person_id'].notna()]):,}")
    print(f"📊 Dòng trống: {len(combined_df[combined_df['person_id'].isna()]):,}")
    
    # Kiểm tra ảnh bị thiếu còn không
    unique_lines = set(combined_df['line_number'].unique())
    expected_lines = set(range(1, 4001))
    still_missing = expected_lines - unique_lines
    
    if not still_missing:
        print("✅ HOÀN HẢO! Tất cả 4000 ảnh đều có trong file")
    else:
        print(f"⚠️  Vẫn thiếu {len(still_missing)} ảnh: {sorted(still_missing)}")
    
    print("=" * 80)
    print("🎉 HOÀN THÀNH CHÈN ẢNH BỊ THIẾU!")
    print("=" * 80)
    
    return True

def main():
    """Hàm main"""
    print("🚀 Bắt đầu chèn ảnh bị thiếu...")
    print()
    
    success = insert_missing_images()
    
    if success:
        print()
        print("✅ Chèn thành công!")
        print("💾 File backup: Train_ImageCaptioning_backup.csv")
    else:
        print()
        print("❌ Chèn thất bại!")

if __name__ == "__main__":
    main()
