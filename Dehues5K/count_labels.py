#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script đếm số lượng label trong folder train và test
Đếm chi tiết từng class_id và thống kê đầy đủ
"""

import os
from pathlib import Path

def count_annotations_in_folder(annotations_folder):
    """
    Đếm số lượng annotations trong folder
    Returns: (total_files, total_annotations, annotations_per_file_stats)
    """
    if not os.path.exists(annotations_folder):
        print(f"❌ Folder không tồn tại: {annotations_folder}")
        return 0, 0, {}
    
    total_files = 0
    total_annotations = 0
    empty_files = 0
    annotations_per_file = []
    class_id_counts = {}  # Đếm số lượng từng class_id
    
    print(f"📖 Scanning folder: {annotations_folder}")
    
    # Đếm các file .txt
    txt_files = list(Path(annotations_folder).glob("*.txt"))
    total_files = len(txt_files)
    
    print(f"📋 Found {total_files} annotation files")
    
    # Đếm số annotations trong mỗi file
    for txt_file in txt_files:
        try:
            with open(txt_file, 'r') as f:
                lines = f.readlines()
                annotation_count = 0
                
                # Parse từng dòng để lấy class_id
                for line in lines:
                    line = line.strip()
                    if line:  # Chỉ xử lý dòng có nội dung
                        parts = line.split()
                        if len(parts) >= 5:  # YOLO format: class_id x y w h
                            class_id = int(parts[0])
                            class_id_counts[class_id] = class_id_counts.get(class_id, 0) + 1
                            annotation_count += 1
                
                if annotation_count == 0:
                    empty_files += 1
                
                annotations_per_file.append(annotation_count)
                total_annotations += annotation_count
        except Exception as e:
            print(f"⚠️ Error reading {txt_file.name}: {e}")
            annotations_per_file.append(0)
            empty_files += 1
    
    # Thống kê
    if annotations_per_file:
        stats = {
            'min': min(annotations_per_file),
            'max': max(annotations_per_file),
            'avg': total_annotations / total_files if total_files > 0 else 0,
            'total_files': total_files,
            'total_annotations': total_annotations,
            'empty_files': empty_files,
            'class_id_counts': class_id_counts
        }
    else:
        stats = {}
    
    return total_files, total_annotations, stats

def main():
    """Hàm main"""
    print("=" * 80)
    print("🔍 COUNTING LABELS IN TRAIN AND TEST DATASETS")
    print("=" * 80)
    print()
    
    # Đường dẫn Google Colab
    base_folder = "/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues"
    
    train_annotations_folder = os.path.join(base_folder, "Train-yolo", "obj_train_data")
    test_annotations_folder = os.path.join(base_folder, "Test-yolo", "obj_train_data")
    
    print(f"📍 Base folder: {base_folder}")
    print(f"📁 Train annotations: {train_annotations_folder}")
    print(f"📁 Test annotations: {test_annotations_folder}")
    print()
    
    # Đếm Train
    print("📊 TRAIN DATASET")
    print("-" * 80)
    train_files, train_annotations, train_stats = count_annotations_in_folder(train_annotations_folder)
    
    if train_stats:
        print(f"✅ Total annotation files: {train_stats['total_files']}")
        print(f"⚠️  Empty files (no labels): {train_stats['empty_files']}")
        print(f"✅ Files with annotations: {train_stats['total_files'] - train_stats['empty_files']}")
        print(f"✅ Total labels: {train_stats['total_annotations']}")
        print(f"📈 Average labels per image: {train_stats['avg']:.2f}")
        print(f"📊 Min labels per image: {train_stats['min']}")
        print(f"📊 Max labels per image: {train_stats['max']}")
        
        # Hiển thị thống kê theo class_id
        if train_stats.get('class_id_counts'):
            print()
            print("🏷️  Label distribution by class_id:")
            print("   " + "-" * 50)
            for class_id in sorted(train_stats['class_id_counts'].keys()):
                count = train_stats['class_id_counts'][class_id]
                percentage = (count / train_stats['total_annotations'] * 100) if train_stats['total_annotations'] > 0 else 0
                class_name = "NGƯỜI" if class_id == 0 else f"CLASS_{class_id}"
                print(f"   Class {class_id} ({class_name:8s}): {count:6d} labels ({percentage:5.2f}%)")
            print("   " + "-" * 50)
    
    print()
    
    # Đếm Test
    print("📊 TEST DATASET")
    print("-" * 80)
    test_files, test_annotations, test_stats = count_annotations_in_folder(test_annotations_folder)
    
    if test_stats:
        print(f"✅ Total annotation files: {test_stats['total_files']}")
        print(f"⚠️  Empty files (no labels): {test_stats['empty_files']}")
        print(f"✅ Files with annotations: {test_stats['total_files'] - test_stats['empty_files']}")
        print(f"✅ Total labels: {test_stats['total_annotations']}")
        print(f"📈 Average labels per image: {test_stats['avg']:.2f}")
        print(f"📊 Min labels per image: {test_stats['min']}")
        print(f"📊 Max labels per image: {test_stats['max']}")
        
        # Hiển thị thống kê theo class_id
        if test_stats.get('class_id_counts'):
            print()
            print("🏷️  Label distribution by class_id:")
            print("   " + "-" * 50)
            for class_id in sorted(test_stats['class_id_counts'].keys()):
                count = test_stats['class_id_counts'][class_id]
                percentage = (count / test_stats['total_annotations'] * 100) if test_stats['total_annotations'] > 0 else 0
                class_name = "NGƯỜI" if class_id == 0 else f"CLASS_{class_id}"
                print(f"   Class {class_id} ({class_name:8s}): {count:6d} labels ({percentage:5.2f}%)")
            print("   " + "-" * 50)
    
    print()
    
    # Tổng kết
    print("=" * 80)
    print("📊 SUMMARY")
    print("=" * 80)
    
    if train_stats and test_stats:
        print(f"Dataset              │ Files  │ Labels  │ Avg Labels/Image │ Class 0 │ Class 1")
        print("-" * 80)
        
        # Train stats
        train_class0 = train_stats['class_id_counts'].get(0, 0)
        train_class1 = train_stats['class_id_counts'].get(1, 0)
        print(f"Train                │ {train_stats['total_files']:6d} │ {train_stats['total_annotations']:7d} │ {train_stats['avg']:14.2f} │ {train_class0:7d} │ {train_class1:7d}")
        
        # Test stats
        test_class0 = test_stats['class_id_counts'].get(0, 0)
        test_class1 = test_stats['class_id_counts'].get(1, 0)
        print(f"Test                 │ {test_stats['total_files']:6d} │ {test_stats['total_annotations']:7d} │ {test_stats['avg']:14.2f} │ {test_class0:7d} │ {test_class1:7d}")
        
        print("-" * 80)
        total_files = train_stats['total_files'] + test_stats['total_files']
        total_labels = train_stats['total_annotations'] + test_stats['total_annotations']
        total_class0 = train_class0 + test_class0
        total_class1 = train_class1 + test_class1
        print(f"TOTAL                │ {total_files:6d} │ {total_labels:7d} │ {total_labels/total_files:14.2f} │ {total_class0:7d} │ {total_class1:7d}")
        
        print()
        print("📊 CHI TIẾT PHÂN BỐ CLASS:")
        print(f"   Class 0 (NGƯỜI): {total_class0:,} labels ({total_class0/total_labels*100:.1f}%)")
        print(f"   Class 1 (KHÁC):  {total_class1:,} labels ({total_class1/total_labels*100:.1f}%)")
    
    print("=" * 80)
    
    # Hiển thị ví dụ một số file
    print()
    print("📄 Sample annotation files:")
    print("-" * 80)
    
    # Sample train files
    if os.path.exists(train_annotations_folder):
        train_sample = list(Path(train_annotations_folder).glob("*.txt"))[:3]
        print("Train samples:")
        for txt_file in train_sample:
            try:
                with open(txt_file, 'r') as f:
                    lines = [line.strip() for line in f.readlines() if line.strip()]
                    class0_count = sum(1 for line in lines if line.startswith('0 '))
                    class1_count = sum(1 for line in lines if line.startswith('1 '))
                    print(f"  {txt_file.name}: {len(lines)} total labels (Class 0: {class0_count}, Class 1: {class1_count})")
                    if lines:
                        print(f"    First annotation: {lines[0]}")
            except:
                pass
    
    print()
    
    # Sample test files
    if os.path.exists(test_annotations_folder):
        test_sample = list(Path(test_annotations_folder).glob("*.txt"))[:3]
        print("Test samples:")
        for txt_file in test_sample:
            try:
                with open(txt_file, 'r') as f:
                    lines = [line.strip() for line in f.readlines() if line.strip()]
                    class0_count = sum(1 for line in lines if line.startswith('0 '))
                    class1_count = sum(1 for line in lines if line.startswith('1 '))
                    print(f"  {txt_file.name}: {len(lines)} total labels (Class 0: {class0_count}, Class 1: {class1_count})")
                    if lines:
                        print(f"    First annotation: {lines[0]}")
            except:
                pass
    
    print()
    print("=" * 80)
    print("✅ HOÀN THÀNH ĐẾM LABELS!")
    print("=" * 80)

if __name__ == "__main__":
    main()















