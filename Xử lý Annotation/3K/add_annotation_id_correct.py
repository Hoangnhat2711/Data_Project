#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🔗 ADD ANNOTATION ID - DEHUES3K (CORRECT)
================================================================================
Script thêm cột Annotation_id vào Label3K.csv để liên kết với annotations3K.json
Sử dụng cột name_converted để mapping với filename trong JSON

Author: AI Assistant
Date: 2024
"""

import json
import pandas as pd
import csv
import os
from collections import defaultdict

def load_annotations():
    """Load annotations từ JSON file"""
    print("📖 Đang đọc annotations3K.json...")
    with open('annotations3K.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print(f"✅ Đã load {len(data['images'])} ảnh và {len(data['annotations'])} annotations")
    return data

def create_image_annotation_mapping(annotations):
    """Tạo mapping từ image_id đến list annotation_ids"""
    mapping = defaultdict(list)
    
    for ann in annotations:
        image_id = ann['image_id']
        annotation_id = ann['id']
        mapping[image_id].append(annotation_id)
    
    print(f"✅ Đã tạo mapping cho {len(mapping)} ảnh")
    return mapping

def create_filename_to_imageid_mapping(images):
    """Tạo mapping từ filename đến image_id"""
    mapping = {}
    
    for img in images:
        filename = img['file_name']
        image_id = img['id']
        mapping[filename] = image_id
    
    print(f"✅ Đã tạo filename mapping cho {len(mapping)} ảnh")
    return mapping

def add_annotation_id_to_csv():
    """Thêm cột Annotation_id vào CSV"""
    
    print("🚀 BẮT ĐẦU THÊM ANNOTATION ID - DEHUES3K (CORRECT)")
    print("=" * 80)
    
    # Load annotations
    data = load_annotations()
    annotations = data['annotations']
    images = data['images']
    
    # Tạo mappings
    image_ann_mapping = create_image_annotation_mapping(annotations)
    filename_to_imageid = create_filename_to_imageid_mapping(images)
    
    # Đọc CSV
    print("📖 Đang đọc Label3K.csv...")
    df = pd.read_csv('Label3K.csv')
    print(f"✅ Đã load {len(df)} dòng từ CSV")
    
    # Thêm cột Annotation_id
    annotation_ids = []
    
    print("🔗 Đang liên kết annotation IDs...")
    matched_count = 0
    
    for idx, row in df.iterrows():
        name_converted = row['name_converted']  # Sử dụng name_converted thay vì image_filename
        person_id = row['person_id']
        
        # Tìm image_id từ name_converted (đã có .jpg)
        filename = name_converted + '.jpg' if not name_converted.endswith('.jpg') else name_converted
        image_id = filename_to_imageid.get(filename)
        
        if image_id is not None:
            # Lấy list annotation_ids cho ảnh này
            ann_ids = image_ann_mapping.get(image_id, [])
            
            # Tìm annotation_id phù hợp với person_id
            if person_id < len(ann_ids):
                annotation_id = ann_ids[int(person_id)]
                matched_count += 1
            else:
                # Nếu person_id vượt quá số lượng annotations, lấy annotation cuối
                annotation_id = ann_ids[-1] if ann_ids else None
        else:
            annotation_id = None
        
        annotation_ids.append(annotation_id)
        
        if (idx + 1) % 1000 == 0:
            print(f"   Đã xử lý {idx + 1}/{len(df)} dòng... (Matched: {matched_count})")
    
    # Thêm cột mới vào DataFrame
    df['Annotation_id'] = annotation_ids
    
    # Sắp xếp lại cột để Annotation_id đứng sau name_converted
    cols = list(df.columns)
    # Tìm vị trí của name_converted
    name_converted_idx = cols.index('name_converted')
    # Tạo danh sách cột mới
    new_cols = cols[:name_converted_idx+1] + ['Annotation_id'] + cols[name_converted_idx+1:-1]
    df = df[new_cols]
    
    # Lưu file mới
    output_file = 'Label3K_with_annotation_id.csv'
    print(f"💾 Đang lưu file {output_file}...")
    df.to_csv(output_file, index=False)
    
    # Thống kê
    print("\n📊 THỐNG KÊ:")
    print("-" * 50)
    print(f"Tổng số dòng: {len(df)}")
    print(f"Số dòng có Annotation_id: {df['Annotation_id'].notna().sum()}")
    print(f"Số dòng thiếu Annotation_id: {df['Annotation_id'].isna().sum()}")
    print(f"Tỷ lệ match: {df['Annotation_id'].notna().sum()/len(df)*100:.1f}%")
    
    # Hiển thị vài ví dụ
    print("\n📋 VÍ DỤ LIÊN KẾT:")
    print("-" * 50)
    sample_df = df[['name_converted', 'person_id', 'Annotation_id']].head(10)
    for idx, row in sample_df.iterrows():
        print(f"{row['name_converted']} | Person {row['person_id']} | Annotation {row['Annotation_id']}")
    
    # Kiểm tra một vài ảnh có nhiều person
    print("\n🔍 KIỂM TRA ẢNH CÓ NHIỀU PERSON:")
    print("-" * 50)
    multi_person = df.groupby('name_converted').size()
    multi_person = multi_person[multi_person > 1].head(5)
    
    for name_converted in multi_person.index:
        img_data = df[df['name_converted'] == name_converted][['name_converted', 'person_id', 'Annotation_id']]
        print(f"\nẢnh: {name_converted}")
        for _, row in img_data.iterrows():
            print(f"  {row['name_converted']} | Person {row['person_id']} | Annotation {row['Annotation_id']}")
    
    # Kiểm tra annotation mapping
    print("\n🔍 KIỂM TRA ANNOTATION MAPPING:")
    print("-" * 50)
    sample_image = df[df['Annotation_id'].notna()]['name_converted'].iloc[0] if df['Annotation_id'].notna().any() else None
    if sample_image:
        sample_data = df[df['name_converted'] == sample_image][['name_converted', 'person_id', 'Annotation_id']]
        print(f"Ví dụ ảnh: {sample_image}")
        for _, row in sample_data.iterrows():
            print(f"  Person {row['person_id']} -> Annotation {row['Annotation_id']}")
    
    print("=" * 80)
    print("🎉 HOÀN THÀNH THÊM ANNOTATION ID!")
    print(f"📁 File: {output_file}")

if __name__ == "__main__":
    add_annotation_id_to_csv()


