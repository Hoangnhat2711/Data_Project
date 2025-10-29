#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script xử lý COCO_Dataset để đổi tên ảnh từ 4 số thành 6 số
DHS5K_0001.jpg -> DHS5K_000001.jpg
Chạy trên Google Colab
"""

import os
import shutil
import json
import csv
from pathlib import Path

def fix_coco_dataset_6digits():
    """Xử lý COCO_Dataset để đổi tên ảnh từ 4 số thành 6 số"""
    
    print("🔄 XỬ LÝ COCO_DATASET - ĐỔI TÊN ẢNH TỪ 4 SỐ THÀNH 6 SỐ")
    print("=" * 70)
    
    # Đường dẫn Google Drive
    base_path = "/content/drive/MyDrive/Deheus-Data/Dehues5K"
    coco_path = os.path.join(base_path, "COCO_Dataset")
    images_path = os.path.join(coco_path, "images")
    annotations_file = os.path.join(coco_path, "annotations.json")
    dataset_info_file = os.path.join(coco_path, "dataset_info.json")
    
    print(f"📁 COCO Dataset path: {coco_path}")
    print(f"🖼️ Images folder: {images_path}")
    print(f"📄 Annotations file: {annotations_file}")
    print("=" * 70)
    
    # Kiểm tra thư mục tồn tại
    if not os.path.exists(coco_path):
        print(f"❌ Không tìm thấy thư mục: {coco_path}")
        return False
    
    if not os.path.exists(images_path):
        print(f"❌ Không tìm thấy thư mục: {images_path}")
        return False
    
    try:
        # 1. Đọc annotations.json để lấy mapping
        print("📖 Đang đọc annotations.json...")
        with open(annotations_file, 'r', encoding='utf-8') as f:
            coco_data = json.load(f)
        
        # Tạo mapping từ tên cũ sang tên mới
        old_to_new_mapping = {}
        
        for image_info in coco_data['images']:
            old_filename = image_info['file_name']
            
            # Kiểm tra format cũ (DHS5K_XXXX.jpg)
            if old_filename.startswith('DHS5K_') and old_filename.endswith('.jpg'):
                # Lấy số từ tên file
                number_part = old_filename.replace('DHS5K_', '').replace('.jpg', '')
                
                try:
                    number = int(number_part)
                    # Tạo tên mới với 6 chữ số
                    new_filename = f"DHS5K_{number:06d}.jpg"
                    old_to_new_mapping[old_filename] = new_filename
                except ValueError:
                    print(f"⚠️ Không thể parse số từ: {old_filename}")
        
        print(f"✅ Tìm thấy {len(old_to_new_mapping)} ảnh cần đổi tên")
        
        # 2. Đổi tên file ảnh
        print("🔄 Đang đổi tên file ảnh...")
        renamed_count = 0
        
        for old_name, new_name in old_to_new_mapping.items():
            old_path = os.path.join(images_path, old_name)
            new_path = os.path.join(images_path, new_name)
            
            if os.path.exists(old_path):
                try:
                    os.rename(old_path, new_path)
                    renamed_count += 1
                    if renamed_count % 100 == 0:
                        print(f"📊 Đã đổi tên {renamed_count} ảnh...")
                except Exception as e:
                    print(f"⚠️ Lỗi đổi tên {old_name}: {e}")
            else:
                print(f"⚠️ Không tìm thấy file: {old_name}")
        
        print(f"✅ Đã đổi tên {renamed_count} ảnh")
        
        # 3. Cập nhật annotations.json
        print("📝 Đang cập nhật annotations.json...")
        for image_info in coco_data['images']:
            old_filename = image_info['file_name']
            if old_filename in old_to_new_mapping:
                image_info['file_name'] = old_to_new_mapping[old_filename]
        
        # Lưu annotations.json đã cập nhật
        with open(annotations_file, 'w', encoding='utf-8') as f:
            json.dump(coco_data, f, indent=2, ensure_ascii=False)
        
        print("✅ Đã cập nhật annotations.json")
        
        # 4. Cập nhật dataset_info.json nếu có
        if os.path.exists(dataset_info_file):
            print("📝 Đang cập nhật dataset_info.json...")
            with open(dataset_info_file, 'r', encoding='utf-8') as f:
                dataset_info = json.load(f)
            
            # Cập nhật thông tin nếu cần
            dataset_info['description'] = "Dehues5K Dataset - COCO v2 Format (6-digit naming)"
            dataset_info['version'] = "2.1"
            
            with open(dataset_info_file, 'w', encoding='utf-8') as f:
                json.dump(dataset_info, f, indent=2, ensure_ascii=False)
            
            print("✅ Đã cập nhật dataset_info.json")
        
        # 5. Kiểm tra kết quả
        print("🔍 Kiểm tra kết quả...")
        
        # Đếm file ảnh trong thư mục
        image_files = [f for f in os.listdir(images_path) if f.endswith('.jpg')]
        print(f"📊 Tổng số ảnh trong thư mục: {len(image_files)}")
        
        # Kiểm tra format tên file
        correct_format = 0
        for filename in image_files[:10]:  # Kiểm tra 10 file đầu
            # Kiểm tra format: DHS5K_XXXXXX.jpg (6 chữ số)
            if (filename.startswith('DHS5K_') and 
                filename.endswith('.jpg') and 
                len(filename) >= 14 and  # Ít nhất 14 ký tự
                filename[6:12].isdigit() and  # 6 chữ số sau DHS5K_
                len(filename[6:12]) == 6):  # Đúng 6 chữ số
                correct_format += 1
            else:
                print(f"⚠️ Format sai: {filename}")
        
        print(f"📋 Format đúng trong 10 file đầu: {correct_format}/10")
        
        # 6. Tạo báo cáo
        print("\n" + "=" * 70)
        print("📊 BÁO CÁO XỬ LÝ COCO_DATASET")
        print("=" * 70)
        print(f"📁 Thư mục: {coco_path}")
        print(f"🖼️ Tổng ảnh: {len(image_files)}")
        print(f"🔄 Đã đổi tên: {renamed_count}")
        print(f"📄 Annotations: {annotations_file}")
        print(f"📄 Dataset info: {dataset_info_file}")
        print("=" * 70)
        print("✅ HOÀN THÀNH XỬ LÝ COCO_DATASET!")
        print("=" * 70)
        
        return True
        
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        return False

if __name__ == "__main__":
    # Chạy script
    success = fix_coco_dataset_6digits()
    
    if not success:
        print("\n❌ CÓ LỖI XẢY RA!")

"""
Script xử lý COCO_Dataset để đổi tên ảnh từ 4 số thành 6 số
DHS5K_0001.jpg -> DHS5K_000001.jpg
Chạy trên Google Colab
"""

import os
import shutil
import json
import csv
from pathlib import Path

def fix_coco_dataset_6digits():
    """Xử lý COCO_Dataset để đổi tên ảnh từ 4 số thành 6 số"""
    
    print("🔄 XỬ LÝ COCO_DATASET - ĐỔI TÊN ẢNH TỪ 4 SỐ THÀNH 6 SỐ")
    print("=" * 70)
    
    # Đường dẫn Google Drive
    base_path = "/content/drive/MyDrive/Deheus-Data/Dehues5K"
    coco_path = os.path.join(base_path, "COCO_Dataset")
    images_path = os.path.join(coco_path, "images")
    annotations_file = os.path.join(coco_path, "annotations.json")
    dataset_info_file = os.path.join(coco_path, "dataset_info.json")
    
    print(f"📁 COCO Dataset path: {coco_path}")
    print(f"🖼️ Images folder: {images_path}")
    print(f"📄 Annotations file: {annotations_file}")
    print("=" * 70)
    
    # Kiểm tra thư mục tồn tại
    if not os.path.exists(coco_path):
        print(f"❌ Không tìm thấy thư mục: {coco_path}")
        return False
    
    if not os.path.exists(images_path):
        print(f"❌ Không tìm thấy thư mục: {images_path}")
        return False
    
    try:
        # 1. Đọc annotations.json để lấy mapping
        print("📖 Đang đọc annotations.json...")
        with open(annotations_file, 'r', encoding='utf-8') as f:
            coco_data = json.load(f)
        
        # Tạo mapping từ tên cũ sang tên mới
        old_to_new_mapping = {}
        
        for image_info in coco_data['images']:
            old_filename = image_info['file_name']
            
            # Kiểm tra format cũ (DHS5K_XXXX.jpg)
            if old_filename.startswith('DHS5K_') and old_filename.endswith('.jpg'):
                # Lấy số từ tên file
                number_part = old_filename.replace('DHS5K_', '').replace('.jpg', '')
                
                try:
                    number = int(number_part)
                    # Tạo tên mới với 6 chữ số
                    new_filename = f"DHS5K_{number:06d}.jpg"
                    old_to_new_mapping[old_filename] = new_filename
                except ValueError:
                    print(f"⚠️ Không thể parse số từ: {old_filename}")
        
        print(f"✅ Tìm thấy {len(old_to_new_mapping)} ảnh cần đổi tên")
        
        # 2. Đổi tên file ảnh
        print("🔄 Đang đổi tên file ảnh...")
        renamed_count = 0
        
        for old_name, new_name in old_to_new_mapping.items():
            old_path = os.path.join(images_path, old_name)
            new_path = os.path.join(images_path, new_name)
            
            if os.path.exists(old_path):
                try:
                    os.rename(old_path, new_path)
                    renamed_count += 1
                    if renamed_count % 100 == 0:
                        print(f"📊 Đã đổi tên {renamed_count} ảnh...")
                except Exception as e:
                    print(f"⚠️ Lỗi đổi tên {old_name}: {e}")
            else:
                print(f"⚠️ Không tìm thấy file: {old_name}")
        
        print(f"✅ Đã đổi tên {renamed_count} ảnh")
        
        # 3. Cập nhật annotations.json
        print("📝 Đang cập nhật annotations.json...")
        for image_info in coco_data['images']:
            old_filename = image_info['file_name']
            if old_filename in old_to_new_mapping:
                image_info['file_name'] = old_to_new_mapping[old_filename]
        
        # Lưu annotations.json đã cập nhật
        with open(annotations_file, 'w', encoding='utf-8') as f:
            json.dump(coco_data, f, indent=2, ensure_ascii=False)
        
        print("✅ Đã cập nhật annotations.json")
        
        # 4. Cập nhật dataset_info.json nếu có
        if os.path.exists(dataset_info_file):
            print("📝 Đang cập nhật dataset_info.json...")
            with open(dataset_info_file, 'r', encoding='utf-8') as f:
                dataset_info = json.load(f)
            
            # Cập nhật thông tin nếu cần
            dataset_info['description'] = "Dehues5K Dataset - COCO v2 Format (6-digit naming)"
            dataset_info['version'] = "2.1"
            
            with open(dataset_info_file, 'w', encoding='utf-8') as f:
                json.dump(dataset_info, f, indent=2, ensure_ascii=False)
            
            print("✅ Đã cập nhật dataset_info.json")
        
        # 5. Kiểm tra kết quả
        print("🔍 Kiểm tra kết quả...")
        
        # Đếm file ảnh trong thư mục
        image_files = [f for f in os.listdir(images_path) if f.endswith('.jpg')]
        print(f"📊 Tổng số ảnh trong thư mục: {len(image_files)}")
        
        # Kiểm tra format tên file
        correct_format = 0
        for filename in image_files[:10]:  # Kiểm tra 10 file đầu
            # Kiểm tra format: DHS5K_XXXXXX.jpg (6 chữ số)
            if (filename.startswith('DHS5K_') and 
                filename.endswith('.jpg') and 
                len(filename) >= 14 and  # Ít nhất 14 ký tự
                filename[6:12].isdigit() and  # 6 chữ số sau DHS5K_
                len(filename[6:12]) == 6):  # Đúng 6 chữ số
                correct_format += 1
            else:
                print(f"⚠️ Format sai: {filename}")
        
        print(f"📋 Format đúng trong 10 file đầu: {correct_format}/10")
        
        # 6. Tạo báo cáo
        print("\n" + "=" * 70)
        print("📊 BÁO CÁO XỬ LÝ COCO_DATASET")
        print("=" * 70)
        print(f"📁 Thư mục: {coco_path}")
        print(f"🖼️ Tổng ảnh: {len(image_files)}")
        print(f"🔄 Đã đổi tên: {renamed_count}")
        print(f"📄 Annotations: {annotations_file}")
        print(f"📄 Dataset info: {dataset_info_file}")
        print("=" * 70)
        print("✅ HOÀN THÀNH XỬ LÝ COCO_DATASET!")
        print("=" * 70)
        
        return True
        
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        return False

if __name__ == "__main__":
    # Chạy script
    success = fix_coco_dataset_6digits()
    
    if not success:
        print("\n❌ CÓ LỖI XẢY RA!")











