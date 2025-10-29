#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🔄 CONVERT YOLO TO COCO V2 FORMAT
================================================================================
Script để chuyển đổi các file YOLO txt thành COCO v2 format
và đưa vào thư mục mới với tên đã convert

Author: AI Assistant
Date: 2024
"""

import os
import json
import shutil
from pathlib import Path
import pandas as pd
from tqdm import tqdm

def parse_yolo_annotation(txt_path):
    """
    Parse YOLO annotation file
    
    Args:
        txt_path (str): Đường dẫn đến file .txt
        
    Returns:
        list: Danh sách annotations
    """
    annotations = []
    try:
        with open(txt_path, 'r') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                    
                parts = line.split()
                if len(parts) >= 5:
                    class_id = int(parts[0])
                    center_x = float(parts[1])
                    center_y = float(parts[2])
                    width = float(parts[3])
                    height = float(parts[4])
                    
                    annotations.append({
                        'class_id': class_id,
                        'center_x': center_x,
                        'center_y': center_y,
                        'width': width,
                        'height': height
                    })
    except Exception as e:
        print(f"⚠️ Error parsing {txt_path}: {e}")
    
    return annotations

def yolo_to_coco_bbox(yolo_bbox, img_width, img_height):
    """
    Chuyển đổi YOLO bbox sang COCO format
    
    Args:
        yolo_bbox (dict): YOLO bbox với center_x, center_y, width, height (normalized)
        img_width (int): Chiều rộng ảnh
        img_height (int): Chiều cao ảnh
        
    Returns:
        list: COCO bbox [x, y, width, height] (absolute pixels)
    """
    # Chuyển từ normalized sang absolute pixels
    center_x = yolo_bbox['center_x'] * img_width
    center_y = yolo_bbox['center_y'] * img_height
    width = yolo_bbox['width'] * img_width
    height = yolo_bbox['height'] * img_height
    
    # Chuyển từ center format sang top-left format
    x = center_x - width / 2
    y = center_y - height / 2
    
    return [x, y, width, height]

def create_coco_annotation(image_id, annotation_id, yolo_annotation, img_width, img_height):
    """
    Tạo COCO annotation từ YOLO annotation
    
    Args:
        image_id (int): ID của ảnh
        annotation_id (int): ID của annotation
        yolo_annotation (dict): YOLO annotation
        img_width (int): Chiều rộng ảnh
        img_height (int): Chiều cao ảnh
        
    Returns:
        dict: COCO annotation
    """
    # Chuyển đổi bbox
    bbox = yolo_to_coco_bbox(yolo_annotation, img_width, img_height)
    
    # Tính area
    area = bbox[2] * bbox[3]
    
    # Tạo COCO annotation
    coco_annotation = {
        "id": annotation_id,
        "image_id": image_id,
        "category_id": yolo_annotation['class_id'] + 1,  # COCO bắt đầu từ 1
        "bbox": bbox,
        "area": area,
        "iscrowd": 0
    }
    
    return coco_annotation

def convert_dataset_to_coco(csv_path, train_yolo_path, test_yolo_path, output_folder):
    """
    Chuyển đổi toàn bộ dataset từ YOLO sang COCO format
    
    Args:
        csv_path (str): Đường dẫn đến Final_ImageCaptioning_fixed.csv
        train_yolo_path (str): Đường dẫn thư mục YOLO train
        test_yolo_path (str): Đường dẫn thư mục YOLO test
        output_folder (str): Thư mục output
    """
    print("🔄 CONVERT YOLO TO COCO V2 FORMAT")
    print("=" * 80)
    print(f"📄 CSV file: {csv_path}")
    print(f"📁 Train YOLO: {train_yolo_path}")
    print(f"📁 Test YOLO: {test_yolo_path}")
    print(f"📁 Output folder: {output_folder}")
    print("=" * 80)
    
    # Tạo thư mục output
    os.makedirs(output_folder, exist_ok=True)
    
    # Đọc CSV để lấy thông tin ảnh
    print("📖 Đang đọc Final_ImageCaptioning_fixed.csv...")
    df = pd.read_csv(csv_path)
    
    # Lấy tất cả unique images (bao gồm cả NaN)
    all_unique_images = df[['name_converted', 'image_filename', 'dataset_type', 'width', 'height']].drop_duplicates()
    all_unique_images = all_unique_images.sort_values('name_converted')
    
    print(f"✅ Tổng số ảnh: {len(all_unique_images)}")
    
    # Đếm ảnh bị thiếu thông tin
    valid_images = all_unique_images.dropna(subset=['width', 'height'])
    missing_info = len(all_unique_images) - len(valid_images)
    if missing_info > 0:
        print(f"⚠️ Có {missing_info} ảnh bị thiếu thông tin width/height (sẽ dùng giá trị mặc định)")
    
    # Sử dụng tất cả ảnh cho COCO annotations
    unique_images = all_unique_images
    
    # Khởi tạo COCO structure
    coco_data = {
        "images": [],
        "annotations": [],
        "categories": [
            {"id": 1, "name": "person", "supercategory": "person"},
            {"id": 2, "name": "class_1", "supercategory": "object"}
        ]
    }
    
    # Biến đếm
    image_id = 1
    annotation_id = 1
    
    print("\n🔄 Đang chuyển đổi từng ảnh...")
    
    for idx, row in tqdm(unique_images.iterrows(), total=len(unique_images), desc="Converting images"):
        name_converted = row['name_converted']
        image_filename = row['image_filename']
        dataset_type = row['dataset_type']
        
        # Xử lý trường hợp width/height là NaN - dùng giá trị mặc định
        if pd.isna(row['width']) or pd.isna(row['height']):
            img_width = 2688  # Giá trị mặc định
            img_height = 1520  # Giá trị mặc định
        else:
            img_width = int(row['width'])
            img_height = int(row['height'])
        
        # Xác định đường dẫn YOLO annotation
        if dataset_type == 'train':
            yolo_annotation_path = os.path.join(train_yolo_path, "obj_train_data", 
                                              image_filename.replace('.jpg', '.txt'))
        else:
            yolo_annotation_path = os.path.join(test_yolo_path, "obj_train_data", 
                                              image_filename.replace('.jpg', '.txt'))
        
        # Tạo tên file mới
        new_image_filename = f"{name_converted}.jpg"
        
        # Thêm thông tin ảnh vào COCO
        coco_image = {
            "id": image_id,
            "file_name": new_image_filename,
            "width": img_width,
            "height": img_height
        }
        coco_data["images"].append(coco_image)
        
        # Parse YOLO annotations
        if os.path.exists(yolo_annotation_path):
            yolo_annotations = parse_yolo_annotation(yolo_annotation_path)
            
            # Chuyển đổi từng annotation
            for yolo_ann in yolo_annotations:
                coco_ann = create_coco_annotation(
                    image_id=image_id,
                    annotation_id=annotation_id,
                    yolo_annotation=yolo_ann,
                    img_width=img_width,
                    img_height=img_height
                )
                coco_data["annotations"].append(coco_ann)
                annotation_id += 1
        
        image_id += 1
    
    # Lưu COCO annotation file
    coco_annotation_file = os.path.join(output_folder, "annotations.json")
    with open(coco_annotation_file, 'w', encoding='utf-8') as f:
        json.dump(coco_data, f, indent=2, ensure_ascii=False)
    
    print(f"\n✅ Đã tạo COCO annotation file: {coco_annotation_file}")
    print(f"📊 Thống kê:")
    print(f"   - Images: {len(coco_data['images'])}")
    print(f"   - Annotations: {len(coco_data['annotations'])}")
    print(f"   - Categories: {len(coco_data['categories'])}")
    
    return coco_data

def copy_and_rename_images(csv_path, train_images_path, test_images_path, output_folder):
    """
    Copy và đổi tên ảnh theo name_converted
    
    Args:
        csv_path (str): Đường dẫn đến Final_ImageCaptioning_fixed.csv
        train_images_path (str): Đường dẫn thư mục ảnh train
        test_images_path (str): Đường dẫn thư mục ảnh test
        output_folder (str): Thư mục output
    """
    print("\n📁 COPY VÀ ĐỔI TÊN ẢNH")
    print("=" * 80)
    
    # Tạo thư mục images
    images_folder = os.path.join(output_folder, "images")
    os.makedirs(images_folder, exist_ok=True)
    
    # Đọc CSV và lấy tất cả ảnh (bao gồm cả NaN)
    df = pd.read_csv(csv_path)
    all_images = df[['name_converted', 'image_filename', 'dataset_type']].drop_duplicates()
    all_images = all_images.sort_values('name_converted')
    
    print(f"📋 Sẽ copy tất cả {len(all_images)} ảnh (bao gồm cả ảnh bị thiếu thông tin)")
    
    # Sử dụng tất cả ảnh cho việc copy
    unique_images = all_images
    
    copied_count = 0
    for idx, row in tqdm(unique_images.iterrows(), total=len(unique_images), desc="Copying images"):
        name_converted = row['name_converted']
        image_filename = row['image_filename']
        dataset_type = row['dataset_type']
        
        # Xác định đường dẫn ảnh gốc
        if dataset_type == 'train':
            source_path = os.path.join(train_images_path, image_filename)
        else:
            source_path = os.path.join(test_images_path, image_filename)
        
        # Tạo tên file mới
        new_filename = f"{name_converted}.jpg"
        dest_path = os.path.join(images_folder, new_filename)
        
        # Copy file
        if os.path.exists(source_path):
            try:
                shutil.copy2(source_path, dest_path)
                copied_count += 1
            except Exception as e:
                print(f"⚠️ Error copying {source_path}: {e}")
        else:
            print(f"⚠️ Source not found: {source_path}")
    
    print(f"\n✅ Đã copy {copied_count}/{len(unique_images)} ảnh")
    print(f"📁 Thư mục images: {images_folder}")

def create_dataset_info(output_folder, coco_data):
    """
    Tạo file thông tin dataset
    
    Args:
        output_folder (str): Thư mục output
        coco_data (dict): Dữ liệu COCO
    """
    print("\n📄 TẠO FILE THÔNG TIN DATASET")
    print("=" * 80)
    
    # Thống kê
    total_images = len(coco_data['images'])
    total_annotations = len(coco_data['annotations'])
    
    # Đếm theo category
    category_counts = {}
    for ann in coco_data['annotations']:
        cat_id = ann['category_id']
        category_counts[cat_id] = category_counts.get(cat_id, 0) + 1
    
    # Tạo thông tin
    info = {
        "dataset_name": "Dehues5K_COCO",
        "description": "Dehues5K dataset converted to COCO v2 format",
        "total_images": total_images,
        "total_annotations": total_annotations,
        "categories": [
            {
                "id": 1,
                "name": "person",
                "count": category_counts.get(1, 0)
            },
            {
                "id": 2,
                "name": "class_1",
                "count": category_counts.get(2, 0)
            }
        ],
        "format": "COCO v2",
        "conversion_date": "2024"
    }
    
    # Lưu file info
    info_file = os.path.join(output_folder, "dataset_info.json")
    with open(info_file, 'w', encoding='utf-8') as f:
        json.dump(info, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Đã tạo file thông tin: {info_file}")
    print(f"📊 Thống kê:")
    print(f"   - Total images: {total_images}")
    print(f"   - Total annotations: {total_annotations}")
    print(f"   - Person annotations: {category_counts.get(1, 0)}")
    print(f"   - Class_1 annotations: {category_counts.get(2, 0)}")

def main():
    """Hàm chính"""
    # ============================================================================
    # CONFIGURATION - ĐIỀU CHỈNH CÁC ĐƯỜNG DẪN TẠI ĐÂY
    # ============================================================================
    
    # Đường dẫn Google Colab
    base_path = "/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues"
    csv_path = "/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Final_ImageCaptioning_fixed.csv"
    
    # Đường dẫn YOLO annotations
    train_yolo_path = os.path.join(base_path, "Train-yolo")
    test_yolo_path = os.path.join(base_path, "Test-yolo")
    
    # Đường dẫn ảnh
    train_images_path = os.path.join(base_path, "train")
    test_images_path = os.path.join(base_path, "test")
    
    # Đường dẫn output
    output_folder = "/content/drive/MyDrive/Deheus-Data/Dehues5K/COCO_Dataset"
    
    # ============================================================================
    # THỰC THI
    # ============================================================================
    
    print("🚀 BẮT ĐẦU CHUYỂN ĐỔI YOLO TO COCO")
    print("=" * 80)
    
    # 1. Chuyển đổi annotations
    coco_data = convert_dataset_to_coco(
        csv_path=csv_path,
        train_yolo_path=train_yolo_path,
        test_yolo_path=test_yolo_path,
        output_folder=output_folder
    )
    
    # 2. Copy và đổi tên ảnh
    copy_and_rename_images(
        csv_path=csv_path,
        train_images_path=train_images_path,
        test_images_path=test_images_path,
        output_folder=output_folder
    )
    
    # 3. Tạo file thông tin dataset
    create_dataset_info(output_folder, coco_data)
    
    print("\n🎉 HOÀN THÀNH CHUYỂN ĐỔI!")
    print("=" * 80)
    print(f"📁 Output folder: {output_folder}")
    print(f"   ├── annotations.json")
    print(f"   ├── dataset_info.json")
    print(f"   └── images/")
    print(f"       ├── DHS5K_0001.jpg")
    print(f"       ├── DHS5K_0002.jpg")
    print(f"       └── ...")
    print("=" * 80)

if __name__ == "__main__":
    main()
