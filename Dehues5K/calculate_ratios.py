#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script tối ưu sử dụng bộ dữ liệu COCO đã gộp
Tính fg_ratio và wh_ratio cho từng ảnh
"""

import pandas as pd
import numpy as np
import cv2
import os
from tqdm import tqdm
import warnings
warnings.filterwarnings('ignore')

def calculate_fg_ratio(image_path):
    """Tính tỷ lệ foreground/background bằng cách phân đoạn"""
    try:
        # Đọc ảnh
        img = cv2.imread(image_path)
        if img is None:
            return np.nan
        
        # Chuyển sang grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Áp dụng Gaussian blur
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        
        # Sử dụng Otsu's thresholding
        _, thresh = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        
        # Morphological operations để làm sạch mask
        kernel = np.ones((3,3), np.uint8)
        thresh = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)
        thresh = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel)
        
        # Tính tỷ lệ foreground
        total_pixels = thresh.size
        foreground_pixels = np.sum(thresh > 0)
        fg_ratio = foreground_pixels / total_pixels
        
        return fg_ratio
        
    except Exception as e:
        print(f"Lỗi tính fg_ratio cho {image_path}: {e}")
        return np.nan

def calculate_wh_ratio(image_path):
    """Tính tỷ lệ width/height"""
    try:
        img = cv2.imread(image_path)
        if img is None:
            return np.nan
        
        height, width = img.shape[:2]
        wh_ratio = width / height
        
        return wh_ratio
        
    except Exception as e:
        print(f"Lỗi tính wh_ratio cho {image_path}: {e}")
        return np.nan

def process_coco_images():
    """Xử lý ảnh từ thư mục COCO đã gộp"""
    
    print("🚀 TÍNH TOÁN FG_RATIO VÀ WH_RATIO SỬ DỤNG COCO DATASET")
    print("=" * 80)
    
    # Đường dẫn trên Google Colab
    base_path = "/content/drive/MyDrive/Deheus-Data/Dehues5K/COCO_Dataset"
    images_path = f"{base_path}/images"
    
    # Đọc file CSV hiện tại
    try:
        df = pd.read_csv("/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Final_ImageCaptioning_fixed_ver2.csv")
        print(f"✅ Đã đọc file CSV: {len(df)} dòng")
    except FileNotFoundError:
        print("❌ Không tìm thấy file Final_ImageCaptioning_fixed_ver2.csv")
        return
    
    # Lấy danh sách ảnh duy nhất
    unique_images = df[['name_converted', 'image_filename', 'dataset_type']].drop_duplicates()
    print(f"📊 Tổng số ảnh duy nhất: {len(unique_images)}")
    
    # Kiểm tra thư mục ảnh
    if not os.path.exists(images_path):
        print(f"❌ Không tìm thấy thư mục ảnh: {images_path}")
        return
    
    # Lấy danh sách ảnh có sẵn trong thư mục
    print("🔍 Đang quét thư mục ảnh...")
    available_images = set()
    
    # Sử dụng tqdm cho việc quét thư mục
    image_files = [f for f in os.listdir(images_path) if f.endswith('.jpg')]
    for filename in tqdm(image_files, desc="📁 Scanning images", unit="file"):
        name_converted = filename.replace('.jpg', '')
        available_images.add(name_converted)
    
    print(f"📁 Số ảnh có sẵn trong thư mục: {len(available_images)}")
    
    # Lọc chỉ những ảnh có sẵn
    unique_images = unique_images[unique_images['name_converted'].isin(available_images)]
    print(f"📊 Số ảnh sẽ xử lý: {len(unique_images)}")
    
    # Khởi tạo cột mới
    fg_ratios = []
    wh_ratios = []
    
    print("🔄 Đang tính toán cho từng ảnh...")
    
    # Tạo thanh tiến trình chi tiết
    progress_bar = tqdm(unique_images.iterrows(), 
                       total=len(unique_images), 
                       desc="🖼️ Processing images",
                       unit="img",
                       bar_format="{l_bar}{bar}| {n_fmt}/{total_fmt} [{elapsed}<{remaining}, {rate_fmt}]")
    
    for idx, row in progress_bar:
        name_converted = row['name_converted']
        
        # Đường dẫn ảnh từ thư mục COCO
        image_path = f"{images_path}/{name_converted}.jpg"
        
        # Tính toán các tỷ lệ
        fg_ratio = calculate_fg_ratio(image_path)
        wh_ratio = calculate_wh_ratio(image_path)
        
        fg_ratios.append(fg_ratio)
        wh_ratios.append(wh_ratio)
        
        # Cập nhật mô tả thanh tiến trình
        progress_bar.set_postfix({
            'Current': name_converted,
            'FG': f"{fg_ratio:.3f}" if not np.isnan(fg_ratio) else "N/A",
            'WH': f"{wh_ratio:.3f}" if not np.isnan(wh_ratio) else "N/A"
        })
        
        # In thông tin chi tiết mỗi 100 ảnh
        if (idx + 1) % 100 == 0:
            print(f"\n📊 Đã xử lý {idx+1}/{len(unique_images)} ảnh")
            print(f"   Ảnh hiện tại: {name_converted}")
            print(f"   fg_ratio: {fg_ratio:.4f}")
            print(f"   wh_ratio: {wh_ratio:.4f}")
    
    progress_bar.close()
    
    # Tạo DataFrame với kết quả
    results_df = unique_images.copy()
    results_df['fg_ratio'] = fg_ratios
    results_df['wh_ratio'] = wh_ratios
    
    # Merge với DataFrame gốc
    print("🔄 Đang merge dữ liệu...")
    with tqdm(total=1, desc="🔗 Merging data", unit="step") as pbar:
        df_enhanced = df.merge(results_df[['name_converted', 'fg_ratio', 'wh_ratio']], 
                              on='name_converted', how='left')
        pbar.update(1)
    
    # Sắp xếp lại thứ tự cột (thêm fg_ratio và wh_ratio vào cuối)
    new_columns = [
        'line_number', 'name_converted', 'image_filename', 'width', 'height',
        'person_id', 'bbox_x1', 'bbox_y1', 'bbox_x2', 'bbox_y2',
        'hat', 'hat_type', 'hat_color', 'mask', 'gloves', 'shirt', 'pants', 'shoes',
        'pose', 'activity', 'dataset_type',
        'pixel_density', 'hue_mean', 'sat_mean', 'val_mean', 'mean', 'std', 'Pattern',
        'fg_ratio', 'wh_ratio'
    ]
    
    # Chọn các cột có trong dataframe
    available_columns = [col for col in new_columns if col in df_enhanced.columns]
    df_final = df_enhanced[available_columns]
    
    # Lưu file ver3
    output_file = "/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Final_ImageCaptioning_fixed_ver3.csv"
    print(f"💾 Đang lưu file: {output_file}")
    
    with tqdm(total=1, desc="💾 Saving file", unit="step") as pbar:
        df_final.to_csv(output_file, index=False)
        pbar.update(1)
    
    print(f"✅ Đã tạo file: {output_file}")
    print(f"📊 Tổng số dòng: {len(df_final)}")
    print(f"📊 Tổng số cột: {len(df_final.columns)}")
    
    # Thống kê fg_ratio và wh_ratio
    print("\n📈 THỐNG KÊ FG_RATIO:")
    fg_stats = df_final['fg_ratio'].describe()
    print(f"  Min: {fg_stats['min']:.4f}")
    print(f"  Max: {fg_stats['max']:.4f}")
    print(f"  Mean: {fg_stats['mean']:.4f}")
    print(f"  Std: {fg_stats['std']:.4f}")
    
    print("\n📈 THỐNG KÊ WH_RATIO:")
    wh_stats = df_final['wh_ratio'].describe()
    print(f"  Min: {wh_stats['min']:.4f}")
    print(f"  Max: {wh_stats['max']:.4f}")
    print(f"  Mean: {wh_stats['mean']:.4f}")
    print(f"  Std: {wh_stats['std']:.4f}")
    
    # Hiển thị mẫu dữ liệu
    print("\n📋 MẪU DỮ LIỆU (5 dòng cuối):")
    sample_cols = ['name_converted', 'image_filename', 'Pattern', 'fg_ratio', 'wh_ratio']
    print(df_final[sample_cols].tail())
    
    print("=" * 80)
    print("🎉 HOÀN THÀNH TÍNH TOÁN FG_RATIO VÀ WH_RATIO!")

if __name__ == "__main__":
    process_coco_images()
