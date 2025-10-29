#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🔍 CHECK COCO RESULTS
================================================================================
Script để kiểm tra kết quả của convert_yolo_to_coco.py
Kiểm tra xem quá trình chuyển đổi đã hoàn thành đầy đủ chưa

Author: AI Assistant
Date: 2024
"""

import os
import json
import pandas as pd
from pathlib import Path

def check_coco_dataset_structure(output_folder):
    """
    Kiểm tra cấu trúc thư mục COCO dataset
    
    Args:
        output_folder (str): Đường dẫn thư mục COCO_Dataset
        
    Returns:
        dict: Kết quả kiểm tra
    """
    print("🔍 KIỂM TRA CẤU TRÚC THƯ MỤC COCO")
    print("=" * 80)
    print(f"📁 Thư mục: {output_folder}")
    print("=" * 80)
    
    results = {
        "folder_exists": False,
        "annotations_exists": False,
        "dataset_info_exists": False,
        "images_folder_exists": False,
        "total_images": 0,
        "missing_files": []
    }
    
    # Kiểm tra thư mục chính
    if os.path.exists(output_folder):
        results["folder_exists"] = True
        print("✅ Thư mục COCO_Dataset tồn tại")
    else:
        print("❌ Thư mục COCO_Dataset không tồn tại")
        results["missing_files"].append("COCO_Dataset/")
        return results
    
    # Kiểm tra annotations.json
    annotations_file = os.path.join(output_folder, "annotations.json")
    if os.path.exists(annotations_file):
        results["annotations_exists"] = True
        print("✅ annotations.json tồn tại")
    else:
        print("❌ annotations.json không tồn tại")
        results["missing_files"].append("annotations.json")
    
    # Kiểm tra dataset_info.json
    info_file = os.path.join(output_folder, "dataset_info.json")
    if os.path.exists(info_file):
        results["dataset_info_exists"] = True
        print("✅ dataset_info.json tồn tại")
    else:
        print("❌ dataset_info.json không tồn tại")
        results["missing_files"].append("dataset_info.json")
    
    # Kiểm tra thư mục images
    images_folder = os.path.join(output_folder, "images")
    if os.path.exists(images_folder):
        results["images_folder_exists"] = True
        print("✅ Thư mục images/ tồn tại")
        
        # Đếm số ảnh
        image_files = [f for f in os.listdir(images_folder) if f.endswith('.jpg')]
        results["total_images"] = len(image_files)
        print(f"📊 Số ảnh trong thư mục: {len(image_files)}")
    else:
        print("❌ Thư mục images/ không tồn tại")
        results["missing_files"].append("images/")
    
    return results

def check_annotations_content(annotations_file):
    """
    Kiểm tra nội dung file annotations.json
    
    Args:
        annotations_file (str): Đường dẫn file annotations.json
        
    Returns:
        dict: Kết quả kiểm tra
    """
    print("\n🔍 KIỂM TRA NỘI DUNG ANNOTATIONS.JSON")
    print("=" * 80)
    
    results = {
        "valid_json": False,
        "has_images": False,
        "has_annotations": False,
        "has_categories": False,
        "total_images": 0,
        "total_annotations": 0,
        "total_categories": 0,
        "errors": []
    }
    
    try:
        with open(annotations_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        results["valid_json"] = True
        print("✅ File JSON hợp lệ")
    except Exception as e:
        print(f"❌ Lỗi đọc JSON: {e}")
        results["errors"].append(f"JSON parse error: {e}")
        return results
    
    # Kiểm tra cấu trúc COCO
    required_keys = ["images", "annotations", "categories"]
    for key in required_keys:
        if key in data:
            print(f"✅ Có key '{key}'")
        else:
            print(f"❌ Thiếu key '{key}'")
            results["errors"].append(f"Missing key: {key}")
    
    # Kiểm tra images
    if "images" in data:
        results["has_images"] = True
        results["total_images"] = len(data["images"])
        print(f"📊 Số images: {len(data['images'])}")
        
        # Kiểm tra format image
        if len(data["images"]) > 0:
            sample_image = data["images"][0]
            required_image_keys = ["id", "file_name", "width", "height"]
            for key in required_image_keys:
                if key in sample_image:
                    print(f"   ✅ Image có key '{key}'")
                else:
                    print(f"   ❌ Image thiếu key '{key}'")
                    results["errors"].append(f"Image missing key: {key}")
    
    # Kiểm tra annotations
    if "annotations" in data:
        results["has_annotations"] = True
        results["total_annotations"] = len(data["annotations"])
        print(f"📊 Số annotations: {len(data['annotations'])}")
        
        # Kiểm tra format annotation
        if len(data["annotations"]) > 0:
            sample_ann = data["annotations"][0]
            required_ann_keys = ["id", "image_id", "category_id", "bbox", "area", "iscrowd"]
            for key in required_ann_keys:
                if key in sample_ann:
                    print(f"   ✅ Annotation có key '{key}'")
                else:
                    print(f"   ❌ Annotation thiếu key '{key}'")
                    results["errors"].append(f"Annotation missing key: {key}")
    
    # Kiểm tra categories
    if "categories" in data:
        results["has_categories"] = True
        results["total_categories"] = len(data["categories"])
        print(f"📊 Số categories: {len(data['categories'])}")
        
        # Kiểm tra format category
        if len(data["categories"]) > 0:
            sample_cat = data["categories"][0]
            required_cat_keys = ["id", "name", "supercategory"]
            for key in required_cat_keys:
                if key in sample_cat:
                    print(f"   ✅ Category có key '{key}'")
                else:
                    print(f"   ❌ Category thiếu key '{key}'")
                    results["errors"].append(f"Category missing key: {key}")
    
    return results

def check_dataset_info(info_file):
    """
    Kiểm tra nội dung file dataset_info.json
    
    Args:
        info_file (str): Đường dẫn file dataset_info.json
        
    Returns:
        dict: Kết quả kiểm tra
    """
    print("\n🔍 KIỂM TRA NỘI DUNG DATASET_INFO.JSON")
    print("=" * 80)
    
    results = {
        "valid_json": False,
        "has_required_keys": False,
        "total_images": 0,
        "total_annotations": 0,
        "errors": []
    }
    
    try:
        with open(info_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        results["valid_json"] = True
        print("✅ File JSON hợp lệ")
    except Exception as e:
        print(f"❌ Lỗi đọc JSON: {e}")
        results["errors"].append(f"JSON parse error: {e}")
        return results
    
    # Kiểm tra các key quan trọng
    important_keys = ["dataset_name", "total_images", "total_annotations", "categories"]
    for key in important_keys:
        if key in data:
            print(f"✅ Có key '{key}': {data[key]}")
            if key == "total_images":
                results["total_images"] = data[key]
            elif key == "total_annotations":
                results["total_annotations"] = data[key]
        else:
            print(f"❌ Thiếu key '{key}'")
            results["errors"].append(f"Missing key: {key}")
    
    if len([k for k in important_keys if k in data]) == len(important_keys):
        results["has_required_keys"] = True
    
    return results

def check_image_naming_convention(images_folder):
    """
    Kiểm tra quy tắc đặt tên ảnh
    
    Args:
        images_folder (str): Đường dẫn thư mục images
        
    Returns:
        dict: Kết quả kiểm tra
    """
    print("\n🔍 KIỂM TRA QUY TẮC ĐẶT TÊN ẢNH")
    print("=" * 80)
    
    results = {
        "total_images": 0,
        "correct_naming": 0,
        "incorrect_naming": 0,
        "missing_images": [],
        "duplicate_names": [],
        "naming_errors": []
    }
    
    if not os.path.exists(images_folder):
        print("❌ Thư mục images không tồn tại")
        return results
    
    image_files = [f for f in os.listdir(images_folder) if f.endswith('.jpg')]
    results["total_images"] = len(image_files)
    
    print(f"📊 Tổng số ảnh: {len(image_files)}")
    
    # Kiểm tra quy tắc đặt tên DHS5K_XXXX.jpg
    expected_names = set()
    actual_names = set()
    
    for i in range(1, 5728):  # DHS5K_0001 đến DHS5K_5727
        expected_name = f"DHS5K_{i:04d}.jpg"
        expected_names.add(expected_name)
    
    for filename in image_files:
        actual_names.add(filename)
        
        # Kiểm tra format DHS5K_XXXX.jpg
        if filename.startswith("DHS5K_") and filename.endswith(".jpg"):
            try:
                # Trích xuất số
                number_part = filename[6:-4]  # Bỏ "DHS5K_" và ".jpg"
                number = int(number_part)
                if 1 <= number <= 5727:
                    results["correct_naming"] += 1
                else:
                    results["naming_errors"].append(f"Số ngoài phạm vi: {filename}")
                    results["incorrect_naming"] += 1
            except ValueError:
                results["naming_errors"].append(f"Format không đúng: {filename}")
                results["incorrect_naming"] += 1
        else:
            results["naming_errors"].append(f"Không bắt đầu bằng DHS5K_: {filename}")
            results["incorrect_naming"] += 1
    
    # Tìm ảnh thiếu
    missing = expected_names - actual_names
    results["missing_images"] = sorted(list(missing))
    
    # Tìm ảnh trùng
    if len(actual_names) != len(image_files):
        results["duplicate_names"] = [name for name in actual_names if image_files.count(name) > 1]
    
    print(f"✅ Ảnh đặt tên đúng: {results['correct_naming']}")
    print(f"❌ Ảnh đặt tên sai: {results['incorrect_naming']}")
    print(f"⚠️ Ảnh thiếu: {len(results['missing_images'])}")
    
    if results["missing_images"]:
        print("📋 Danh sách ảnh thiếu (10 đầu tiên):")
        for missing in results["missing_images"][:10]:
            print(f"   - {missing}")
        if len(results["missing_images"]) > 10:
            print(f"   ... và {len(results['missing_images']) - 10} ảnh khác")
    
    if results["naming_errors"]:
        print("📋 Lỗi đặt tên (10 đầu tiên):")
        for error in results["naming_errors"][:10]:
            print(f"   - {error}")
        if len(results["naming_errors"]) > 10:
            print(f"   ... và {len(results['naming_errors']) - 10} lỗi khác")
    
    return results

def generate_summary_report(structure_results, annotations_results, info_results, naming_results):
    """
    Tạo báo cáo tổng kết
    
    Args:
        structure_results (dict): Kết quả kiểm tra cấu trúc
        annotations_results (dict): Kết quả kiểm tra annotations
        info_results (dict): Kết quả kiểm tra dataset_info
        naming_results (dict): Kết quả kiểm tra đặt tên
    """
    print("\n" + "=" * 80)
    print("📊 BÁO CÁO TỔNG KẾT")
    print("=" * 80)
    
    # Tính điểm tổng thể
    total_score = 0
    max_score = 0
    
    # Cấu trúc thư mục (25 điểm)
    max_score += 25
    if structure_results["folder_exists"]:
        total_score += 5
    if structure_results["annotations_exists"]:
        total_score += 10
    if structure_results["dataset_info_exists"]:
        total_score += 5
    if structure_results["images_folder_exists"]:
        total_score += 5
    
    # Nội dung annotations (35 điểm)
    max_score += 35
    if annotations_results["valid_json"]:
        total_score += 10
    if annotations_results["has_images"]:
        total_score += 10
    if annotations_results["has_annotations"]:
        total_score += 10
    if annotations_results["has_categories"]:
        total_score += 5
    
    # Nội dung dataset_info (15 điểm)
    max_score += 15
    if info_results["valid_json"]:
        total_score += 5
    if info_results["has_required_keys"]:
        total_score += 10
    
    # Đặt tên ảnh (25 điểm)
    max_score += 25
    if naming_results["correct_naming"] == 5727:
        total_score += 25
    elif naming_results["correct_naming"] > 0:
        total_score += int(25 * naming_results["correct_naming"] / 5727)
    
    # Hiển thị kết quả
    print(f"🎯 ĐIỂM TỔNG THỂ: {total_score}/{max_score} ({total_score/max_score*100:.1f}%)")
    print()
    
    print("📁 CẤU TRÚC THƯ MỤC:")
    print(f"   ✅ Thư mục COCO_Dataset: {'Có' if structure_results['folder_exists'] else 'Không'}")
    print(f"   ✅ annotations.json: {'Có' if structure_results['annotations_exists'] else 'Không'}")
    print(f"   ✅ dataset_info.json: {'Có' if structure_results['dataset_info_exists'] else 'Không'}")
    print(f"   ✅ Thư mục images/: {'Có' if structure_results['images_folder_exists'] else 'Không'}")
    print(f"   📊 Số ảnh: {structure_results['total_images']}")
    
    print("\n📄 ANNOTATIONS.JSON:")
    print(f"   ✅ JSON hợp lệ: {'Có' if annotations_results['valid_json'] else 'Không'}")
    print(f"   📊 Images: {annotations_results['total_images']}")
    print(f"   📊 Annotations: {annotations_results['total_annotations']}")
    print(f"   📊 Categories: {annotations_results['total_categories']}")
    
    print("\n📄 DATASET_INFO.JSON:")
    print(f"   ✅ JSON hợp lệ: {'Có' if info_results['valid_json'] else 'Không'}")
    print(f"   📊 Images: {info_results['total_images']}")
    print(f"   📊 Annotations: {info_results['total_annotations']}")
    
    print("\n🖼️ ĐẶT TÊN ẢNH:")
    print(f"   📊 Tổng ảnh: {naming_results['total_images']}")
    print(f"   ✅ Đặt tên đúng: {naming_results['correct_naming']}")
    print(f"   ❌ Đặt tên sai: {naming_results['incorrect_naming']}")
    print(f"   ⚠️ Ảnh thiếu: {len(naming_results['missing_images'])}")
    
    # Kết luận
    print("\n" + "=" * 80)
    if total_score >= max_score * 0.9:
        print("🎉 HOÀN THÀNH XUẤT SẮC! Dataset COCO đã được tạo thành công.")
    elif total_score >= max_score * 0.7:
        print("✅ HOÀN THÀNH TỐT! Dataset COCO đã được tạo với một số vấn đề nhỏ.")
    elif total_score >= max_score * 0.5:
        print("⚠️ HOÀN THÀNH MỘT PHẦN! Dataset COCO có một số vấn đề cần khắc phục.")
    else:
        print("❌ CHƯA HOÀN THÀNH! Dataset COCO có nhiều vấn đề cần xử lý.")
    print("=" * 80)

def main():
    """Hàm chính"""
    # ============================================================================
    # CONFIGURATION - ĐIỀU CHỈNH ĐƯỜNG DẪN TẠI ĐÂY
    # ============================================================================
    
    # Đường dẫn Google Colab
    output_folder = "/content/drive/MyDrive/Deheus-Data/Dehues5K/COCO_Dataset"
    
    # ============================================================================
    # THỰC THI KIỂM TRA
    # ============================================================================
    
    print("🔍 KIỂM TRA KẾT QUẢ CONVERT_YOLO_TO_COCO.PY")
    print("=" * 80)
    
    # 1. Kiểm tra cấu trúc thư mục
    structure_results = check_coco_dataset_structure(output_folder)
    
    # 2. Kiểm tra nội dung annotations.json
    annotations_file = os.path.join(output_folder, "annotations.json")
    annotations_results = {}
    if os.path.exists(annotations_file):
        annotations_results = check_annotations_content(annotations_file)
    else:
        print("\n❌ Không thể kiểm tra annotations.json - file không tồn tại")
        annotations_results = {"valid_json": False, "total_images": 0, "total_annotations": 0}
    
    # 3. Kiểm tra nội dung dataset_info.json
    info_file = os.path.join(output_folder, "dataset_info.json")
    info_results = {}
    if os.path.exists(info_file):
        info_results = check_dataset_info(info_file)
    else:
        print("\n❌ Không thể kiểm tra dataset_info.json - file không tồn tại")
        info_results = {"valid_json": False, "total_images": 0, "total_annotations": 0}
    
    # 4. Kiểm tra quy tắc đặt tên ảnh
    images_folder = os.path.join(output_folder, "images")
    naming_results = {}
    if os.path.exists(images_folder):
        naming_results = check_image_naming_convention(images_folder)
    else:
        print("\n❌ Không thể kiểm tra thư mục images - thư mục không tồn tại")
        naming_results = {"total_images": 0, "correct_naming": 0, "incorrect_naming": 0}
    
    # 5. Tạo báo cáo tổng kết
    generate_summary_report(structure_results, annotations_results, info_results, naming_results)

if __name__ == "__main__":
    main()


