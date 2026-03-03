#!/usr/bin/env python3
"""
Image Resizer - 批量调整图片尺寸
"""

import os
import argparse
from PIL import Image
import sys


def resize_image(input_path: str, output_path: str, size: tuple, maintain_ratio: bool = True):
    """调整单张图片尺寸"""
    try:
        with Image.open(input_path) as img:
            if maintain_ratio:
                img.thumbnail(size, Image.Resampling.LANCZOS)
            else:
                img = img.resize(size, Image.Resampling.LANCZOS)
            
            # 确保输出目录存在
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            img.save(output_path)
            return True
    except Exception as e:
        print(f"Error processing {input_path}: {e}", file=sys.stderr)
        return False


def batch_resize(input_dir: str, output_dir: str, size: tuple, maintain_ratio: bool = True,
                 extensions: tuple = ('.jpg', '.jpeg', '.png', '.webp', '.bmp')):
    """批量调整图片尺寸"""
    success = 0
    failed = 0
    
    for root, dirs, files in os.walk(input_dir):
        for filename in files:
            if not filename.lower().endswith(extensions):
                continue
            
            input_path = os.path.join(root, filename)
            rel_path = os.path.relpath(input_path, input_dir)
            output_path = os.path.join(output_dir, rel_path)
            
            if resize_image(input_path, output_path, size, maintain_ratio):
                success += 1
                print(f"✓ {filename}")
            else:
                failed += 1
    
    print(f"\n完成! 成功: {success}, 失败: {failed}")
    return success, failed


def parse_size(size_str: str) -> tuple:
    """解析尺寸字符串"""
    if 'x' in size_str.lower():
        width, height = size_str.lower().split('x')
        return (int(width), int(height))
    else:
        # 视为宽度，保持比例
        return (int(size_str), int(size_str))


def main():
    parser = argparse.ArgumentParser(description='Image Resizer - 批量调整图片尺寸')
    parser.add_argument('--input', '-i', required=True, help='输入目录或文件')
    parser.add_argument('--output', '-o', required=True, help='输出目录')
    parser.add_argument('--size', '-s', default='800x600', help='目标尺寸 (例如: 800x600)')
    parser.add_argument('--maintain-ratio', '-r', action='store_true', default=True,
                        help='保持宽高比')
    parser.add_argument('--force', '-f', action='store_true', 
                        help='不保持宽高比，强制调整')
    
    args = parser.parse_args()
    
    if args.force:
        args.maintain_ratio = False
    
    size = parse_size(args.size)
    print(f"目标尺寸: {size[0]}x{size[1]}, 保持比例: {args.maintain_ratio}")
    
    if os.path.isfile(args.input):
        # 单文件处理
        output_path = os.path.join(args.output, os.path.basename(args.input))
        if resize_image(args.input, output_path, size, args.maintain_ratio):
            print(f"✓ 已保存到 {output_path}")
    else:
        # 批量处理
        batch_resize(args.input, args.output, size, args.maintain_ratio)


if __name__ == '__main__':
    main()
