#!/usr/bin/env python3
"""
Script để thêm cột name_converted cho Dehues3K
Tạo tên DHS3K_0001 đến DHS3K_2942
"""

import csv
import os
from collections import defaultdict

def add_name_converted_column():
    """Thêm cột name_converted vào merge.csv"""
    
    input_file = "merge.csv"
    output_file = "merge_with_names.csv"
    backup_file = "merge_backup.csv"
    
    print("🚀 THÊM CỘT NAME_CONVERTED CHO DEHUES3K")
    print("=" * 50)
    
    # Tạo backup
    if os.path.exists(input_file):
        print(f"📋 Creating backup: {backup_file}")
        os.rename(input_file, backup_file)
        print("✅ Backup created")
    
    # Đọc dữ liệu
    print(f"📖 Reading {backup_file}...")
    
    with open(backup_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    
    print(f"✅ Loaded {len(rows)} rows")
    
    # Tạo mapping image_id -> name_converted
    image_id_to_name = {}
    unique_image_ids = set()
    
    for row in rows:
        image_id = int(row['image_id'])
        unique_image_ids.add(image_id)
    
    # Sắp xếp image_id và tạo tên
    sorted_image_ids = sorted(unique_image_ids)
    
    for i, image_id in enumerate(sorted_image_ids):
        name_converted = f"DHS3K_{i+1:06d}"
        image_id_to_name[image_id] = name_converted
    
    print(f"✅ Created {len(image_id_to_name)} name mappings")
    print(f"   First: DHS3K_000001 (image_id: {min(sorted_image_ids)})")
    print(f"   Last: DHS3K_{len(image_id_to_name):06d} (image_id: {max(sorted_image_ids)})")
    
    # Thêm cột name_converted
    print("🔄 Adding name_converted column...")
    
    # Lấy fieldnames và thêm name_converted sau image_id
    fieldnames = list(rows[0].keys())
    name_converted_index = fieldnames.index('image_id') + 1
    fieldnames.insert(name_converted_index, 'name_converted')
    
    # Cập nhật rows
    for row in rows:
        image_id = int(row['image_id'])
        row['name_converted'] = image_id_to_name[image_id]
    
    # Ghi file mới
    print(f"💾 Writing to {output_file}...")
    
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    
    print(f"✅ Saved {len(rows)} rows to {output_file}")
    
    # Thống kê
    print("\n📊 THỐNG KÊ")
    print("=" * 30)
    print(f"📸 Tổng số ảnh unique: {len(unique_image_ids)}")
    print(f"📝 Tổng số annotations: {len(rows)}")
    print(f"🏷️ Name format: DHS3K_XXXX")
    
    # Kiểm tra consistency
    print("\n🔍 KIỂM TRA CONSISTENCY")
    print("=" * 30)
    
    # Đếm annotations per image
    annotations_per_image = defaultdict(int)
    for row in rows:
        image_id = int(row['image_id'])
        annotations_per_image[image_id] += 1
    
    print(f"📊 Annotations per image:")
    print(f"   Min: {min(annotations_per_image.values())}")
    print(f"   Max: {max(annotations_per_image.values())}")
    print(f"   Avg: {sum(annotations_per_image.values()) / len(annotations_per_image):.2f}")
    
    # Kiểm tra name_converted consistency
    name_consistency = defaultdict(set)
    for row in rows:
        image_id = int(row['image_id'])
        name_converted = row['name_converted']
        name_consistency[image_id].add(name_converted)
    
    inconsistent_images = [img_id for img_id, names in name_consistency.items() if len(names) > 1]
    
    if inconsistent_images:
        print(f"⚠️ Found {len(inconsistent_images)} images with inconsistent names!")
        for img_id in inconsistent_images[:5]:  # Show first 5
            print(f"   Image {img_id}: {name_consistency[img_id]}")
    else:
        print("✅ All images have consistent name_converted values")
    
    print("\n🎉 HOÀN THÀNH THÊM CỘT NAME_CONVERTED!")

if __name__ == "__main__":
    add_name_converted_column()
