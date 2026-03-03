# AutoScr - 自动化任务脚本集

![Python](https://img.shields.io/badge/python-3.8+-blue)
![License](https://img.shields.io/badge/license-MIT-green)
[![Stars](https://img.shields.io/github/stars/Lullice-THU/autoscr?style=social)](https://github.com/Lullice-THU/autoscr/stargazers)

一个实用的自动化任务脚本集合，帮助你自动化日常重复工作。

## ⭐ 如果对你有帮助

请给我们点个 Star ⭐

## 脚本列表

### 📧 邮件自动化
- `email_sender.py` - 批量发送邮件
- `email_parser.py` - 解析和分类邮件

### 📊 数据处理
- `csv_processor.py` - CSV数据处理工具
- `excel_merger.py` - 合并Excel文件
- `json_formatter.py` - JSON格式化转换

### 🖼️ 媒体处理
- `image_resizer.py` - 批量调整图片尺寸
- `image_watermark.py` - 批量添加水印

### 🔄 文件管理
- `file_organizer.py` - 自动整理文件
- `duplicate_finder.py` - 查找重复文件

### 🌐 API 相关
- `api_tester.py` - API批量测试工具
- `web_scraper.py` - 简易网页抓取

## 安装

```bash
pip install -r requirements.txt
```

## 使用示例

### CSV处理
```bash
python csv_processor.py --input data.csv --operation sort --column name
```

### 图片缩放
```bash
python image_resizer.py --input ./images --output ./output --size 800x600
```

### 文件整理
```bash
python file_organizer.py --source ./downloads --rule extension
```

## 环境变量

部分脚本需要环境变量配置：
```bash
export SMTP_HOST="smtp.gmail.com"
export SMTP_PORT="587"
export SMTP_USER="your@email.com"
export SMTP_PASS="your-password"
```

## License

MIT
