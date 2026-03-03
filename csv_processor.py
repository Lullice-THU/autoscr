#!/usr/bin/env python3
"""
CSV Processor - CSV数据处理工具
支持: 排序、去重、筛选、统计
"""

import argparse
import csv
import sys
from collections import Counter
from typing import List, Dict, Any


def load_csv(filepath: str) -> List[Dict[str, Any]]:
    """加载CSV文件"""
    with open(filepath, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return list(reader)


def save_csv(data: List[Dict[str, Any]], filepath: str, fieldnames: List[str] = None):
    """保存CSV文件"""
    if not data:
        return
    if fieldnames is None:
        fieldnames = data[0].keys()
    
    with open(filepath, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


def sort_csv(data: List[Dict], column: str, reverse: bool = False) -> List[Dict]:
    """排序"""
    return sorted(data, key=lambda x: x.get(column, ''), reverse=reverse)


def deduplicate(data: List[Dict], columns: List[str]) -> List[Dict]:
    """去重"""
    seen = set()
    result = []
    for row in data:
        key = tuple(row.get(col, '') for col in columns)
        if key not in seen:
            seen.add(key)
            result.append(row)
    return result


def filter_csv(data: List[Dict], column: str, value: str, operator: str = 'eq') -> List[Dict]:
    """筛选"""
    operators = {
        'eq': lambda x, y: x == y,
        'ne': lambda x, y: x != y,
        'contains': lambda x, y: y in x,
        'gt': lambda x, y: float(x) > float(y) if x.isdigit() else x > y,
        'lt': lambda x, y: float(x) < float(y) if x.isdigit() else x < y,
    }
    
    op = operators.get(operator, operators['eq'])
    return [row for row in data if op(row.get(column, ''), value)]


def stats_csv(data: List[Dict], column: str) -> Dict:
    """统计"""
    values = [row.get(column, '') for row in data if row.get(column)]
    counter = Counter(values)
    return {
        'total': len(data),
        'unique': len(counter),
        'most_common': counter.most_common(10),
        'empty': len([v for v in values if not v])
    }


def main():
    parser = argparse.ArgumentParser(description='CSV Processor - CSV数据处理工具')
    parser.add_argument('--input', '-i', required=True, help='输入文件')
    parser.add_argument('--output', '-o', help='输出文件')
    parser.add_argument('--operation', '-op', choices=['sort', 'dedupe', 'filter', 'stats'], 
                        default='sort', help='操作类型')
    parser.add_argument('--column', '-c', help='列名')
    parser.add_argument('--columns', '-cs', nargs='+', help='多列(去重)')
    parser.add_argument('--value', '-v', help='筛选值')
    parser.add_argument('--operator', '-opr', default='eq', 
                        choices=['eq', 'ne', 'contains', 'gt', 'lt'], help='运算符')
    parser.add_argument('--reverse', '-r', action='store_true', help='反向排序')
    
    args = parser.parse_args()
    
    # 加载数据
    try:
        data = load_csv(args.input)
    except Exception as e:
        print(f"Error loading CSV: {e}", file=sys.stderr)
        sys.exit(1)
    
    # 执行操作
    if args.operation == 'sort':
        if not args.column:
            print("Error: --column required for sort", file=sys.stderr)
            sys.exit(1)
        data = sort_csv(data, args.column, args.reverse)
    
    elif args.operation == 'dedupe':
        if not args.columns:
            print("Error: --columns required for dedupe", file=sys.stderr)
            sys.exit(1)
        data = deduplicate(data, args.columns)
    
    elif args.operation == 'filter':
        if not args.column or not args.value:
            print("Error: --column and --value required for filter", file=sys.stderr)
            sys.exit(1)
        data = filter_csv(data, args.column, args.value, args.operator)
    
    elif args.operation == 'stats':
        if not args.column:
            print("Error: --column required for stats", file=sys.stderr)
            sys.exit(1)
        stats = stats_csv(data, args.column)
        print(f"Total rows: {stats['total']}")
        print(f"Unique values: {stats['unique']}")
        print(f"Empty values: {stats['empty']}")
        print("Most common:")
        for val, count in stats['most_common']:
            print(f"  {val}: {count}")
        return
    
    # 保存结果
    if args.output:
        save_csv(data, args.output)
        print(f"Saved to {args.output}")
    else:
        # 打印前10行
        for i, row in enumerate(data[:10]):
            print(row)
        if len(data) > 10:
            print(f"... and {len(data) - 10} more rows")


if __name__ == '__main__':
    main()
