#!/usr/bin/env python3
"""
Script để vẽ cây thư mục cho Dehues3K
Hiển thị đường dẫn tuyệt đối và giới hạn 60 files/thư mục
"""

import os
import sys
from pathlib import Path

def format_size(size_bytes):
    """Chuyển đổi bytes sang định dạng dễ đọc"""
    if size_bytes == 0:
        return "0 B"
    
    size_names = ["B", "KB", "MB", "GB", "TB"]
    i = 0
    while size_bytes >= 1024 and i < len(size_names) - 1:
        size_bytes /= 1024.0
        i += 1
    
    return f"{size_bytes:.2f} {size_names[i]}"

def get_directory_size(path):
    """Tính tổng kích thước của thư mục"""
    total_size = 0
    try:
        for dirpath, dirnames, filenames in os.walk(path):
            for filename in filenames:
                filepath = os.path.join(dirpath, filename)
                if os.path.exists(filepath):
                    total_size += os.path.getsize(filepath)
    except (OSError, IOError):
        pass
    return total_size

def tree_viewer(root_path, max_files=60, max_depth=None, current_depth=0):
    """
    Vẽ cây thư mục với giới hạn số file hiển thị
    
    Args:
        root_path: Đường dẫn thư mục gốc
        max_files: Số file tối đa hiển thị trong mỗi thư mục
        max_depth: Độ sâu tối đa (None = không giới hạn)
        current_depth: Độ sâu hiện tại
    """
    
    # Kiểm tra thư mục có tồn tại không
    if not os.path.exists(root_path):
        print(f"❌ Thư mục không tồn tại: {root_path}")
        return
    
    if not os.path.isdir(root_path):
        print(f"❌ Đường dẫn không phải là thư mục: {root_path}")
        return
    
    # Kiểm tra độ sâu
    if max_depth is not None and current_depth > max_depth:
        return
    
    try:
        # Lấy danh sách items trong thư mục
        items = os.listdir(root_path)
        items.sort(key=lambda x: (not os.path.isdir(os.path.join(root_path, x)), x.lower()))
        
        # Tách thư mục và file
        dirs = []
        files = []
        
        for item in items:
            item_path = os.path.join(root_path, item)
            if os.path.isdir(item_path):
                dirs.append(item)
            else:
                files.append(item)
        
        # Hiển thị thư mục con
        for i, dir_name in enumerate(dirs):
            dir_path = os.path.join(root_path, dir_name)
            is_last_dir = (i == len(dirs) - 1) and len(files) == 0
            
            # Ký tự cho cây
            if current_depth == 0:
                prefix = "📁 "
            else:
                prefix = "│   " * (current_depth - 1)
                if is_last_dir:
                    prefix += "└── "
                else:
                    prefix += "├── "
            
            # Tính kích thước thư mục
            try:
                dir_size = get_directory_size(dir_path)
                size_str = f" ({format_size(dir_size)})"
            except:
                size_str = ""
            
            print(f"{prefix}📁 {dir_name}{size_str}")
            
            # Đệ quy cho thư mục con
            tree_viewer(dir_path, max_files, max_depth, current_depth + 1)
        
        # Hiển thị files
        if files:
            # Giới hạn số file hiển thị
            display_files = files[:max_files]
            hidden_files = len(files) - max_files
            
            for i, file_name in enumerate(display_files):
                file_path = os.path.join(root_path, file_name)
                is_last_file = (i == len(display_files) - 1) and hidden_files == 0
                
                # Ký tự cho cây
                if current_depth == 0:
                    prefix = "📄 "
                else:
                    prefix = "│   " * (current_depth - 1)
                    if is_last_file and hidden_files == 0:
                        prefix += "└── "
                    else:
                        prefix += "├── "
                
                # Kích thước file
                try:
                    file_size = os.path.getsize(file_path)
                    size_str = f" ({format_size(file_size)})"
                except:
                    size_str = ""
                
                print(f"{prefix}📄 {file_name}{size_str}")
            
            # Thông báo nếu có file bị ẩn
            if hidden_files > 0:
                prefix = "│   " * current_depth
                print(f"{prefix}└── ... và {hidden_files} file khác")
    
    except PermissionError:
        print(f"⚠️ Không có quyền truy cập: {root_path}")
    except Exception as e:
        print(f"❌ Lỗi khi đọc thư mục {root_path}: {e}")

def get_statistics(root_path):
    """Tính thống kê tổng quan"""
    total_dirs = 0
    total_files = 0
    total_size = 0
    
    try:
        for dirpath, dirnames, filenames in os.walk(root_path):
            total_dirs += len(dirnames)
            total_files += len(filenames)
            
            for filename in filenames:
                filepath = os.path.join(dirpath, filename)
                if os.path.exists(filepath):
                    total_size += os.path.getsize(filepath)
    except Exception as e:
        print(f"⚠️ Lỗi khi tính thống kê: {e}")
    
    return total_dirs, total_files, total_size

def main():
    """Hàm chính"""
    print("🌳 DIRECTORY TREE VIEWER - DEHUES3K")
    print("=" * 60)
    
    # Đường dẫn mặc định
    default_path = "/content/drive/MyDrive/Deheus-Data/Dehues3K"
    
    # Lấy đường dẫn từ argument hoặc sử dụng mặc định
    if len(sys.argv) > 1:
        # Lọc bỏ các flag như -f, --help, etc. và các đường dẫn kernel
        args = []
        for arg in sys.argv[1:]:
            if (not arg.startswith('-') 
                and 'kernel-' not in arg 
                and 'jupyter' not in arg
                and (os.path.isdir(arg) if os.path.exists(arg) else True)):
                args.append(arg)
        if args:
            root_path = args[0]
        else:
            root_path = default_path
    else:
        root_path = default_path
    
    print(f"📍 Sử dụng đường dẫn: {root_path}")
    print(f"📁 Đường dẫn: {root_path}")
    
    # Kiểm tra nếu đường dẫn là kernel file
    if 'kernel-' in root_path or 'jupyter' in root_path:
        print("⚠️ Phát hiện đường dẫn kernel Jupyter, sử dụng đường dẫn mặc định")
        root_path = default_path
        print(f"📍 Chuyển sang đường dẫn: {root_path}")
    
    print("=" * 60)
    
    # Kiểm tra thư mục
    if not os.path.exists(root_path):
        print(f"❌ Đường dẫn không tồn tại: {root_path}")
        return
    
    if not os.path.isdir(root_path):
        print(f"❌ Đường dẫn không phải là thư mục: {root_path}")
        return
    
    # Thống kê
    print("📊 Đang tính thống kê...")
    total_dirs, total_files, total_size = get_statistics(root_path)
    
    print("🌳 CÂY THƯ MỤC")
    print("=" * 60)
    print(f"📁 Root: {root_path}")
    print(f"🔢 Giới hạn: 60 files/thư mục")
    print(f"📊 Độ sâu: Không giới hạn")
    print("=" * 60)
    
    # Vẽ cây thư mục
    tree_viewer(root_path, max_files=60)
    
    print("=" * 60)
    print("📊 THỐNG KÊ")
    print("=" * 60)
    print(f"📁 Tổng số thư mục: {total_dirs}")
    print(f"📄 Tổng số files: {total_files}")
    print(f"💾 Tổng kích thước: {format_size(total_size)}")
    print("=" * 60)
    print("✅ HOÀN THÀNH HIỂN THỊ CÂY THƯ MỤC!")
    print("=" * 60)

if __name__ == "__main__":
    main()
