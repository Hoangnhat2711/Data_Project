#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script chuyển đổi XML annotations sang COCO v2 format cho Dehues3K
Chạy trên Google Colab với đường dẫn Google Drive
"""

import os
import xml.etree.ElementTree as ET
import json
import shutil
from pathlib import Path
import pandas as pd
from tqdm import tqdm

def load_name_converted_mapping(csv_path):
    """Load mapping từ image_id sang name_converted từ CSV"""
    print("📖 Đang đọc mapping name_converted...")
    
    try:
        df = pd.read_csv(csv_path)
        # Tạo mapping từ image_id sang name_converted
        mapping = {}
        for _, row in df.iterrows():
            image_id = row['image_id']
            name_converted = row['name_converted']
            mapping[image_id] = name_converted
        
        print(f"✅ Đã load {len(mapping)} mappings")
        return mapping
    except Exception as e:
        print(f"❌ Lỗi đọc CSV: {e}")
        return {}

def parse_xml_annotations(xml_path, name_mapping):
    """Parse XML annotations và chuyển sang COCO format"""
    print("📖 Đang parse XML annotations...")
    
    tree = ET.parse(xml_path)
    root = tree.getroot()
    
    # COCO format structure
    coco_data = {
        "images": [],
        "annotations": [],
        "categories": [
            {"id": 1, "name": "person", "supercategory": "person"}
        ]
    }
    
    annotation_id = 1
    
    # Parse từng ảnh
    for image in tqdm(root.findall('image'), desc="Processing images"):
        image_id = int(image.get('id'))
        image_name = image.get('name')
        image_width = int(image.get('width'))
        image_height = int(image.get('height'))
        
        # Lấy name_converted từ mapping dựa trên image_id
        name_converted = name_mapping.get(image_id, f"DHS3K_{image_id:06d}")
        
        # Tạo tên file mới
        new_filename = f"{name_converted}.jpg"
        
        # Thêm vào images
        image_info = {
            "id": image_id,
            "file_name": new_filename,
            "width": image_width,
            "height": image_height
        }
        coco_data["images"].append(image_info)
        
        # Parse annotations cho ảnh này
        for box in image.findall('box'):
            if box.get('label') == 'Person':
                # Lấy tọa độ bounding box
                xtl = float(box.get('xtl'))
                ytl = float(box.get('ytl'))
                xbr = float(box.get('xbr'))
                ybr = float(box.get('ybr'))
                
                # Chuyển đổi sang COCO format (x, y, width, height)
                x = xtl
                y = ytl
                width = xbr - xtl
                height = ybr - ytl
                
                # Đảm bảo tọa độ hợp lệ
                if width > 0 and height > 0 and x >= 0 and y >= 0:
                    annotation = {
                        "id": annotation_id,
                        "image_id": image_id,
                        "category_id": 1,
                        "bbox": [x, y, width, height],
                        "area": width * height,
                        "iscrowd": 0
                    }
                    coco_data["annotations"].append(annotation)
                    annotation_id += 1
    
    print(f"✅ Đã parse {len(coco_data['images'])} images và {len(coco_data['annotations'])} annotations")
    return coco_data

def copy_and_rename_images(images_folder, output_images_folder, name_mapping, csv_path):
    """Copy và rename ảnh theo name_converted"""
    print("📁 Đang copy và rename ảnh...")
    
    # Tạo thư mục output
    os.makedirs(output_images_folder, exist_ok=True)
    
    # Load CSV để lấy image_file từ image_id
    df = pd.read_csv(csv_path)
    id_to_filename = dict(zip(df['image_id'], df['image_file']))
    
    copied_count = 0
    
    for image_id, name_converted in tqdm(name_mapping.items(), desc="Copying images"):
        # Lấy tên file gốc từ CSV
        image_file = id_to_filename.get(image_id)
        
        if image_file:
            # Bỏ tiền tố thư mục nếu có (Label_3K_DeHues_v2/)
            actual_filename = os.path.basename(image_file)
            src_path = os.path.join(images_folder, actual_filename)
            
            if os.path.exists(src_path):
                dst_path = os.path.join(output_images_folder, f"{name_converted}.jpg")
                
                try:
                    shutil.copy2(src_path, dst_path)
                    copied_count += 1
                except Exception as e:
                    print(f"⚠️ Lỗi copy {actual_filename}: {e}")
            else:
                print(f"⚠️ Không tìm thấy ảnh: {actual_filename}")
        else:
            print(f"⚠️ Không tìm thấy image_file cho image_id {image_id}")
    
    print(f"✅ Đã copy {copied_count} ảnh")

def main():
    """Hàm chính"""
    print("🚀 CHUYỂN ĐỔI XML SANG COCO V2 - DEHUES3K")
    print("=" * 60)
    
    # Đường dẫn Google Drive
    base_path = "/content/drive/MyDrive/Deheus-Data/Dehues3K"
    
    # Input paths
    xml_path = os.path.join(base_path, "Label_3K_DeHues_v2_cvat", "annotations.xml")
    images_folder = os.path.join(base_path, "Image_3K_DeHues_v2")
    csv_path = os.path.join(base_path, "mergeCaptioning_with_names.csv")
    
    # Output paths
    output_folder = os.path.join(base_path, "COCO_Dataset_3K")
    output_images_folder = os.path.join(output_folder, "images")
    annotations_file = os.path.join(output_folder, "annotations.json")
    dataset_info_file = os.path.join(output_folder, "dataset_info.json")
    
    print(f"📄 XML file: {xml_path}")
    print(f"📁 Images folder: {images_folder}")
    print(f"📊 CSV file: {csv_path}")
    print(f"📁 Output folder: {output_folder}")
    print("=" * 60)
    
    # Kiểm tra files tồn tại
    if not os.path.exists(xml_path):
        print(f"❌ Không tìm thấy XML file: {xml_path}")
        return
    
    if not os.path.exists(images_folder):
        print(f"❌ Không tìm thấy images folder: {images_folder}")
        return
    
    if not os.path.exists(csv_path):
        print(f"❌ Không tìm thấy CSV file: {csv_path}")
        return
    
    # Tạo thư mục output
    os.makedirs(output_folder, exist_ok=True)
    
    # 1. Load name_converted mapping
    name_mapping = load_name_converted_mapping(csv_path)
    if not name_mapping:
        print("❌ Không thể load name_converted mapping")
        return
    
    # 2. Parse XML và chuyển sang COCO
    coco_data = parse_xml_annotations(xml_path, name_mapping)
    
    # 3. Copy và rename ảnh
    copy_and_rename_images(images_folder, output_images_folder, name_mapping, csv_path)
    
    # 4. Lưu annotations.json
    print("💾 Đang lưu annotations.json...")
    with open(annotations_file, 'w', encoding='utf-8') as f:
        json.dump(coco_data, f, indent=2, ensure_ascii=False)
    
    # 5. Tạo dataset_info.json
    dataset_info = {
        "description": "Dehues3K Dataset - COCO v2 Format",
        "version": "2.0",
        "year": 2024,
        "contributor": "Dehues3K Team",
        "date_created": "2024-01-01",
        "total_images": len(coco_data['images']),
        "total_annotations": len(coco_data['annotations']),
        "categories": coco_data['categories']
    }
    
    with open(dataset_info_file, 'w', encoding='utf-8') as f:
        json.dump(dataset_info, f, indent=2, ensure_ascii=False)
    
    # 6. Tạo summary
    print("\n" + "=" * 60)
    print("📊 KẾT QUẢ CHUYỂN ĐỔI")
    print("=" * 60)
    print(f"📁 Output folder: {output_folder}")
    print(f"📄 Annotations: {annotations_file}")
    print(f"📄 Dataset info: {dataset_info_file}")
    print(f"🖼️ Images folder: {output_images_folder}")
    print(f"📊 Total images: {len(coco_data['images'])}")
    print(f"📊 Total annotations: {len(coco_data['annotations'])}")
    print(f"📊 Categories: {len(coco_data['categories'])}")
    print("=" * 60)
    print("✅ HOÀN THÀNH CHUYỂN ĐỔI XML SANG COCO V2!")
    print("=" * 60)

if __name__ == "__main__":
    main()
