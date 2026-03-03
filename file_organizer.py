#!/usr/bin/env python3
"""
File Organizer - 自动整理文件
"""

import os
import shutil
import argparse
import hashlib
from pathlib import Path
from collections import defaultdict


def get_file_hash(filepath: str) -> str:
    """获取文件MD5哈希"""
    hash_md5 = hashlib.md5()
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            hash_md5.update(chunk)
    return hash_md5.hexdigest()


def organize_by_extension(source_dir: str, target_dir: str, move: bool = False):
    """按扩展名整理"""
    action = shutil.move if move else shutil.copy2
    
    for root, dirs, files in os.walk(source_dir):
        for filename in files:
            if filename.startswith('.'):
                continue
            
            ext = Path(filename).suffix.lower()
            if not ext:
                ext = 'no_extension'
            
            source_path = os.path.join(root, filename)
            target_subdir = os.path.join(target_dir, ext[1:] if ext.startswith('.') else ext)
            os.makedirs(target_subdir, exist_ok=True)
            
            target_path = os.path.join(target_subdir, filename)
            
            try:
                action(source_path, target_path)
                print(f"✓ {filename} -> {ext}")
            except Exception as e:
                print(f"✗ {filename}: {e}")


def organize_by_date(source_dir: str, target_dir: str, move: bool = False):
    """按日期整理"""
    action = shutil.move if move else shutil.copy2
    
    for root, dirs, files in os.walk(source_dir):
        for filename in files:
            source_path = os.path.join(root, filename)
            
            # 获取修改时间
            mtime = os.path.getmtime(source_path)
            
            # 使用日期作为子目录名
            from datetime import datetime
            date_str = datetime.fromtimestamp(mtime).strftime('%Y-%m-%d')
            
            target_subdir = os.path.join(target_dir, date_str)
            os.makedirs(target_subdir, exist_ok=True)
            
            target_path = os.path.join(target_subdir, filename)
            
            try:
                action(source_path, target_path)
                print(f"✓ {filename} -> {date_str}")
            except Exception as e:
                print(f"✗ {filename}: {e}")


def find_duplicates(directory: str) -> dict:
    """查找重复文件"""
    hash_map = defaultdict(list)
    
    for root, dirs, files in os.walk(directory):
        for filename in files:
            filepath = os.path.join(root, filename)
            try:
                file_hash = get_file_hash(filepath)
                hash_map[file_hash].append(filepath)
            except Exception as e:
                print(f"Error: {filepath}: {e}")
    
    # 返回有重复的
    return {k: v for k, v in hash_map.items() if len(v) > 1}


def main():
    parser = argparse.ArgumentParser(description='File Organizer - 自动整理文件')
    parser.add_argument('--source', '-s', required=True, help='源目录')
    parser.add_argument('--target', '-t', required=True, help='目标目录')
    parser.add_argument('--mode', '-m', choices=['ext', 'date', 'duplicates'], 
                        default='ext', help='整理模式')
    parser.add_argument('--move', action='store_true', help='移动文件(默认是复制)')
    
    args = parser.parse_args()
    
    if args.mode == 'ext':
        organize_by_extension(args.source, args.target, args.move)
    elif args.mode == 'date':
        organize_by_date(args.source, args.target, args.move)
    elif args.mode == 'duplicates':
        duplicates = find_duplicates(args.source)
        if duplicates:
            print("找到重复文件:")
            for hash_val, files in duplicates.items():
                print(f"\n{hash_val[:8]}... ({len(files)} 个)")
                for f in files:
                    print(f"  - {f}")
        else:
            print("没有找到重复文件")


if __name__ == '__main__':
    main()
