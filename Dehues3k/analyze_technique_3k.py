#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script phân tích kỹ thuật ảnh cho Dehues3K
Tạo file analyze_technique_3k.csv với các thông số kỹ thuật
Chạy trên Google Colab
"""

import os
import cv2
import numpy as np
import pandas as pd
from tqdm import tqdm
import json
from pathlib import Path

def calculate_image_metrics(image_path, bbox_count=0):
    """Tính toán các thông số kỹ thuật của ảnh"""
    try:
        # Đọc ảnh
        img = cv2.imread(image_path)
        if img is None:
            return None
        
        # Chuyển đổi sang RGB
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        height, width = img_rgb.shape[:2]
        
        # 1. Tỷ lệ height/width
        r_hw = f"{height}x{width}"
        
        # 2. Pixel density (pixels per inch - ước tính)
        pixel_density = 1.0  # Default value
        
        # 3. Chuyển sang HSV để tính hue, saturation, brightness
        img_hsv = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2HSV)
        h, s, v = cv2.split(img_hsv)
        
        # Hue (0-179)
        hue_min = int(np.min(h))
        hue_max = int(np.max(h))
        hue_mean = float(np.mean(h))
        
        # Saturation (0-255)
        saturation_min = int(np.min(s))
        saturation_max = int(np.max(s))
        saturation_mean = float(np.mean(s))
        
        # Brightness/Value (0-255)
        brightness_min = int(np.min(v))
        brightness_max = int(np.max(v))
        brightness_mean = float(np.mean(v))
        
        # 4. Mean và std tổng thể (RGB)
        mean_overall = float(np.mean(img_rgb))
        std_overall = float(np.std(img_rgb))
        
        # 5. R-FBG (Ratio Foreground/Background) - ước tính
        # Sử dụng edge detection để ước tính foreground
        gray = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY)
        edges = cv2.Canny(gray, 50, 150)
        edge_pixels = np.sum(edges > 0)
        total_pixels = height * width
        r_fbg = edge_pixels / total_pixels if total_pixels > 0 else 0.0
        
        return {
            'r_hw': r_hw,
            'pixel_density': pixel_density,
            'hue_min': hue_min,
            'hue_max': hue_max,
            'hue_mean': hue_mean,
            'saturation_min': saturation_min,
            'saturation_max': saturation_max,
            'saturation_mean': saturation_mean,
            'brightness_min': brightness_min,
            'brightness_max': brightness_max,
            'brightness_mean': brightness_mean,
            'mean_overall': mean_overall,
            'std_overall': std_overall,
            'r_fbg': r_fbg,
            'bbox_count': bbox_count
        }
        
    except Exception as e:
        print(f"❌ Lỗi xử lý ảnh {image_path}: {e}")
        return None

def main():
    """Hàm chính"""
    print("🚀 PHÂN TÍCH KỸ THUẬT ẢNH - DEHUES3K")
    print("=" * 60)
    
    # Đường dẫn
    images_folder = "/content/drive/MyDrive/Deheus-Data/Dehues3K/COCO_Dataset_3K/images"
    output_file = "/content/drive/MyDrive/Deheus-Data/Dehues3K/analyze_technique_3k.csv"
    
    print(f"📁 Images folder: {images_folder}")
    print(f"💾 Output file: {output_file}")
    print("=" * 60)
    
    # Kiểm tra thư mục ảnh
    if not os.path.exists(images_folder):
        print(f"❌ Không tìm thấy thư mục: {images_folder}")
        return
    
    # Lấy danh sách ảnh
    image_files = [f for f in os.listdir(images_folder) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    image_files.sort()  # Sắp xếp theo tên
    
    print(f"📊 Tìm thấy {len(image_files)} ảnh")
    
    if len(image_files) == 0:
        print("❌ Không có ảnh nào trong thư mục")
        return
    
    # Đọc annotations.json để lấy bbox_count
    print("📖 Đang đọc annotations.json...")
    bbox_mapping = {}  # image_filename -> bbox_count
    annotations_path = "/content/drive/MyDrive/Deheus-Data/Dehues3K/COCO_Dataset_3K/annotations.json"
    
    if os.path.exists(annotations_path):
        try:
            with open(annotations_path, 'r') as f:
                coco_data = json.load(f)
            
            # Tạo mapping image_filename -> bbox_count
            for img_info in coco_data['images']:
                image_filename = img_info['file_name']
                image_id = img_info['id']
                # Đếm annotations cho ảnh này (chỉ label Person - category_id = 1)
                bbox_count = sum(1 for ann in coco_data['annotations'] 
                               if ann['image_id'] == image_id and ann.get('category_id') == 1)
                bbox_mapping[image_filename] = bbox_count
            
            print(f"✅ Đã load {len(bbox_mapping)} bbox mappings")
        except Exception as e:
            print(f"⚠️ Lỗi đọc annotations: {e}")
    else:
        print("⚠️ Không tìm thấy annotations.json")
    
    # Tạo DataFrame để lưu kết quả
    results = []
    
    print("🔄 Bắt đầu phân tích ảnh...")
    
    for image_file in tqdm(image_files, desc="Processing images"):
        image_path = os.path.join(images_folder, image_file)
        
        # Lấy tên file không có extension
        name_without_ext = os.path.splitext(image_file)[0]
        
        # Lấy bbox_count từ mapping
        bbox_count = bbox_mapping.get(image_file, 0)
        
        # Tính toán metrics
        metrics = calculate_image_metrics(image_path, bbox_count)
        
        if metrics is not None:
            # Tạo record
            record = {
                'name_converted': name_without_ext,
                'image_filename': image_file,
                'dataset_type': '3k',  # Dehues3K dataset
                **metrics
            }
            results.append(record)
        else:
            print(f"⚠️ Bỏ qua ảnh: {image_file}")
    
    # Tạo DataFrame và lưu CSV
    if results:
        df = pd.DataFrame(results)
        
        # Sắp xếp cột theo thứ tự yêu cầu
        column_order = [
            'name_converted', 'image_filename', 'dataset_type', 'r_hw', 'pixel_density',
            'hue_min', 'hue_max', 'hue_mean', 'saturation_min', 'saturation_max', 'saturation_mean',
            'brightness_min', 'brightness_max', 'brightness_mean', 'mean_overall', 'std_overall',
            'r_fbg', 'bbox_count'
        ]
        
        df = df[column_order]
        
        # Lưu CSV
        df.to_csv(output_file, index=False)
        
        print(f"\n✅ Đã tạo file: {output_file}")
        print(f"📊 Tổng số ảnh đã phân tích: {len(df)}")
        print(f"📋 Số cột: {len(df.columns)}")
        
        # Hiển thị sample
        print("\n📋 Sample data:")
        print(df.head())
        
        # Thống kê
        print(f"\n📊 Thống kê:")
        print(f"- Hue mean: {df['hue_mean'].mean():.2f}")
        print(f"- Saturation mean: {df['saturation_mean'].mean():.2f}")
        print(f"- Brightness mean: {df['brightness_mean'].mean():.2f}")
        print(f"- R-FBG mean: {df['r_fbg'].mean():.4f}")
        print(f"- Bbox count mean: {df['bbox_count'].mean():.2f}")
        
    else:
        print("❌ Không có dữ liệu để lưu")
    
    print("\n" + "=" * 60)
    print("✅ HOÀN THÀNH PHÂN TÍCH KỸ THUẬT!")
    print("=" * 60)

if __name__ == "__main__":
    main()

"""
Script phân tích kỹ thuật ảnh cho Dehues3K
Tạo file analyze_technique_3k.csv với các thông số kỹ thuật
Chạy trên Google Colab
"""

import os
import cv2
import numpy as np
import pandas as pd
from tqdm import tqdm
import json
from pathlib import Path

def calculate_image_metrics(image_path, bbox_count=0):
    """Tính toán các thông số kỹ thuật của ảnh"""
    try:
        # Đọc ảnh
        img = cv2.imread(image_path)
        if img is None:
            return None
        
        # Chuyển đổi sang RGB
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        height, width = img_rgb.shape[:2]
        
        # 1. Tỷ lệ height/width
        r_hw = f"{height}x{width}"
        
        # 2. Pixel density (pixels per inch - ước tính)
        pixel_density = 1.0  # Default value
        
        # 3. Chuyển sang HSV để tính hue, saturation, brightness
        img_hsv = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2HSV)
        h, s, v = cv2.split(img_hsv)
        
        # Hue (0-179)
        hue_min = int(np.min(h))
        hue_max = int(np.max(h))
        hue_mean = float(np.mean(h))
        
        # Saturation (0-255)
        saturation_min = int(np.min(s))
        saturation_max = int(np.max(s))
        saturation_mean = float(np.mean(s))
        
        # Brightness/Value (0-255)
        brightness_min = int(np.min(v))
        brightness_max = int(np.max(v))
        brightness_mean = float(np.mean(v))
        
        # 4. Mean và std tổng thể (RGB)
        mean_overall = float(np.mean(img_rgb))
        std_overall = float(np.std(img_rgb))
        
        # 5. R-FBG (Ratio Foreground/Background) - ước tính
        # Sử dụng edge detection để ước tính foreground
        gray = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY)
        edges = cv2.Canny(gray, 50, 150)
        edge_pixels = np.sum(edges > 0)
        total_pixels = height * width
        r_fbg = edge_pixels / total_pixels if total_pixels > 0 else 0.0
        
        return {
            'r_hw': r_hw,
            'pixel_density': pixel_density,
            'hue_min': hue_min,
            'hue_max': hue_max,
            'hue_mean': hue_mean,
            'saturation_min': saturation_min,
            'saturation_max': saturation_max,
            'saturation_mean': saturation_mean,
            'brightness_min': brightness_min,
            'brightness_max': brightness_max,
            'brightness_mean': brightness_mean,
            'mean_overall': mean_overall,
            'std_overall': std_overall,
            'r_fbg': r_fbg,
            'bbox_count': bbox_count
        }
        
    except Exception as e:
        print(f"❌ Lỗi xử lý ảnh {image_path}: {e}")
        return None

def main():
    """Hàm chính"""
    print("🚀 PHÂN TÍCH KỸ THUẬT ẢNH - DEHUES3K")
    print("=" * 60)
    
    # Đường dẫn
    images_folder = "/content/drive/MyDrive/Deheus-Data/Dehues3K/COCO_Dataset_3K/images"
    output_file = "/content/drive/MyDrive/Deheus-Data/Dehues3K/analyze_technique_3k.csv"
    
    print(f"📁 Images folder: {images_folder}")
    print(f"💾 Output file: {output_file}")
    print("=" * 60)
    
    # Kiểm tra thư mục ảnh
    if not os.path.exists(images_folder):
        print(f"❌ Không tìm thấy thư mục: {images_folder}")
        return
    
    # Lấy danh sách ảnh
    image_files = [f for f in os.listdir(images_folder) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    image_files.sort()  # Sắp xếp theo tên
    
    print(f"📊 Tìm thấy {len(image_files)} ảnh")
    
    if len(image_files) == 0:
        print("❌ Không có ảnh nào trong thư mục")
        return
    
    # Đọc annotations.json để lấy bbox_count
    print("📖 Đang đọc annotations.json...")
    bbox_mapping = {}  # image_filename -> bbox_count
    annotations_path = "/content/drive/MyDrive/Deheus-Data/Dehues3K/COCO_Dataset_3K/annotations.json"
    
    if os.path.exists(annotations_path):
        try:
            with open(annotations_path, 'r') as f:
                coco_data = json.load(f)
            
            # Tạo mapping image_filename -> bbox_count
            for img_info in coco_data['images']:
                image_filename = img_info['file_name']
                image_id = img_info['id']
                # Đếm annotations cho ảnh này (chỉ label Person - category_id = 1)
                bbox_count = sum(1 for ann in coco_data['annotations'] 
                               if ann['image_id'] == image_id and ann.get('category_id') == 1)
                bbox_mapping[image_filename] = bbox_count
            
            print(f"✅ Đã load {len(bbox_mapping)} bbox mappings")
        except Exception as e:
            print(f"⚠️ Lỗi đọc annotations: {e}")
    else:
        print("⚠️ Không tìm thấy annotations.json")
    
    # Tạo DataFrame để lưu kết quả
    results = []
    
    print("🔄 Bắt đầu phân tích ảnh...")
    
    for image_file in tqdm(image_files, desc="Processing images"):
        image_path = os.path.join(images_folder, image_file)
        
        # Lấy tên file không có extension
        name_without_ext = os.path.splitext(image_file)[0]
        
        # Lấy bbox_count từ mapping
        bbox_count = bbox_mapping.get(image_file, 0)
        
        # Tính toán metrics
        metrics = calculate_image_metrics(image_path, bbox_count)
        
        if metrics is not None:
            # Tạo record
            record = {
                'name_converted': name_without_ext,
                'image_filename': image_file,
                'dataset_type': '3k',  # Dehues3K dataset
                **metrics
            }
            results.append(record)
        else:
            print(f"⚠️ Bỏ qua ảnh: {image_file}")
    
    # Tạo DataFrame và lưu CSV
    if results:
        df = pd.DataFrame(results)
        
        # Sắp xếp cột theo thứ tự yêu cầu
        column_order = [
            'name_converted', 'image_filename', 'dataset_type', 'r_hw', 'pixel_density',
            'hue_min', 'hue_max', 'hue_mean', 'saturation_min', 'saturation_max', 'saturation_mean',
            'brightness_min', 'brightness_max', 'brightness_mean', 'mean_overall', 'std_overall',
            'r_fbg', 'bbox_count'
        ]
        
        df = df[column_order]
        
        # Lưu CSV
        df.to_csv(output_file, index=False)
        
        print(f"\n✅ Đã tạo file: {output_file}")
        print(f"📊 Tổng số ảnh đã phân tích: {len(df)}")
        print(f"📋 Số cột: {len(df.columns)}")
        
        # Hiển thị sample
        print("\n📋 Sample data:")
        print(df.head())
        
        # Thống kê
        print(f"\n📊 Thống kê:")
        print(f"- Hue mean: {df['hue_mean'].mean():.2f}")
        print(f"- Saturation mean: {df['saturation_mean'].mean():.2f}")
        print(f"- Brightness mean: {df['brightness_mean'].mean():.2f}")
        print(f"- R-FBG mean: {df['r_fbg'].mean():.4f}")
        print(f"- Bbox count mean: {df['bbox_count'].mean():.2f}")
        
    else:
        print("❌ Không có dữ liệu để lưu")
    
    print("\n" + "=" * 60)
    print("✅ HOÀN THÀNH PHÂN TÍCH KỸ THUẬT!")
    print("=" * 60)

if __name__ == "__main__":
    main()











