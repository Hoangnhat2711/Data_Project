#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script vẽ cây thư mục - Đơn giản và hiệu quả
"""

import os
from pathlib import Path

def get_file_icon(filename):
    """Trả về icon phù hợp với loại file"""
    ext = Path(filename).suffix.lower()
    icon_map = {
        '.py': '🐍', '.txt': '📄', '.md': '📝', '.json': '📋', '.csv': '📊', '.xml': '📋',
        '.jpg': '🖼️', '.jpeg': '🖼️', '.png': '🖼️', '.gif': '🖼️',
        '.mp4': '🎬', '.avi': '🎬', '.zip': '📦', '.rar': '📦',
        '.pdf': '📕', '.doc': '📘', '.docx': '📘', '.xls': '📗', '.xlsx': '📗',
    }
    return icon_map.get(ext, '📄')

def format_size(size_bytes):
    """Format kích thước file"""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} TB"

def draw_tree(root_path, max_files=100, prefix="", is_last=True):
    """Vẽ cây thư mục đệ quy"""
    path = Path(root_path)
    
    # Kiểm tra là thư mục
    if not path.is_dir():
        return
    
    # Lấy thông tin thư mục
    try:
        items = sorted(path.iterdir(), key=lambda x: (x.is_file(), x.name.lower()))
        dirs = [item for item in items if item.is_dir()]
        files = [item for item in items if item.is_file()]
    except PermissionError:
        print(f"{prefix}{'└──' if is_last else '├──'} ⚠️  [Permission Denied]")
        return
    
    total_items = len(dirs) + len(files)
    
    # Vẽ thư mục hiện tại
    icon = "📁"
    try:
        count = len(list(path.iterdir()))
        count_text = f" ({count} items)"
    except:
        count_text = ""
    
    print(f"{prefix}{'└──' if is_last else '├──'} {icon} {path.name}{count_text}")
    print(f"{prefix}{'    ' if is_last else '│   '}   📍 {path.resolve()}")
    
    # Giới hạn số lượng
    if total_items > max_files:
        print(f"{prefix}{'    ' if is_last else '│   '}├── ⚠️  [{total_items} items - chỉ hiển thị {max_files} đầu tiên]")
        dirs = dirs[:max_files]
        files = files[:max_files]
    
    # Vẽ thư mục con
    for i, item in enumerate(dirs):
        new_prefix = prefix + ("    " if is_last else "│   ")
        draw_tree(item, max_files, new_prefix, i == len(dirs) - 1 and len(files) == 0)
    
    # Vẽ files
    for i, item in enumerate(files):
        is_last_file = i == len(files) - 1
        icon = get_file_icon(item.name)
        try:
            size = os.path.getsize(item)
            size_text = f" ({format_size(size)})"
        except:
            size_text = ""
        print(f"{prefix}{'    ' if is_last else '│   '}{'└──' if is_last_file else '├──'} {icon} {item.name}{size_text}")

def main():
    import sys
    
    print("🌳 DIRECTORY TREE VIEWER")
    print("=" * 80)
    
    # Đường dẫn mặc định
    default_path = "/content/drive/MyDrive/Deheus-Data/Dehues5K"
    
    # Lấy đường dẫn từ arguments (bỏ qua flags)
    root_path = None
    if len(sys.argv) > 1:
        for arg in sys.argv[1:]:
            if not arg.startswith('-') and Path(arg).is_dir():
                root_path = arg
                break
    
    # Sử dụng mặc định nếu không có
    if root_path is None:
        root_path = default_path
        print(f"📍 Sử dụng đường dẫn mặc định")
    else:
        print(f"📍 Sử dụng đường dẫn từ argument")
    
    print(f"📁 Đường dẫn: {root_path}")
    print()
    
    # Kiểm tra tồn tại
    if not os.path.exists(root_path):
        print(f"❌ Đường dẫn không tồn tại: {root_path}")
        return
    
    if not Path(root_path).is_dir():
        print(f"❌ Đây không phải là thư mục: {root_path}")
        return
    
    # Vẽ cây
    print("=" * 80)
    print("🌳 CÂY THƯ MỤC")
    print("=" * 80)
    print()
    
    print(f"📁 {Path(root_path).name}/")
    draw_tree(root_path, max_files=100)
    
    # Thống kê
    print()
    print("=" * 80)
    print("📊 THỐNG KÊ")
    print("=" * 80)
    
    total_dirs = 0
    total_files = 0
    total_size = 0
    
    for root, dirs, files in os.walk(root_path):
        total_dirs += len(dirs)
        total_files += len(files)
        for file in files:
            try:
                total_size += os.path.getsize(os.path.join(root, file))
            except:
                pass
    
    print(f"📁 Tổng số thư mục: {total_dirs}")
    print(f"📄 Tổng số files: {total_files}")
    print(f"💾 Tổng kích thước: {format_size(total_size)}")
    print("=" * 80)

if __name__ == "__main__":
    main()














