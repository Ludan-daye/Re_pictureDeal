"""生成图文对照HTML报告"""
import json
import os
from pathlib import Path

OUTPUT_DIR = "./outputs/position_test"
RESULTS_FILE = os.path.join(OUTPUT_DIR, "results.json")

# 读取结果
with open(RESULTS_FILE, 'r', encoding='utf-8') as f:
    results = json.load(f)

# 生成HTML
html = """
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>FLUX 位置理解能力测试报告</title>
    <style>
        body {
            font-family: 'Arial', 'Microsoft YaHei', sans-serif;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background: #f5f5f5;
        }
        h1 {
            text-align: center;
            color: #333;
            margin-bottom: 40px;
        }
        .test-item {
            background: white;
            margin-bottom: 40px;
            padding: 30px;
            border-radius: 8px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }
        .item-header {
            display: flex;
            justify-content: space-between;
            margin-bottom: 20px;
            padding-bottom: 15px;
            border-bottom: 2px solid #eee;
        }
        .item-id {
            font-size: 24px;
            font-weight: bold;
            color: #2196F3;
        }
        .item-category {
            background: #4CAF50;
            color: white;
            padding: 5px 15px;
            border-radius: 20px;
            font-size: 14px;
        }
        .prompt-section {
            margin-bottom: 20px;
        }
        .prompt-label {
            font-weight: bold;
            color: #666;
            margin-bottom: 8px;
        }
        .prompt-en {
            font-size: 16px;
            line-height: 1.6;
            color: #333;
            margin-bottom: 15px;
            padding: 10px;
            background: #f8f9fa;
            border-left: 4px solid #2196F3;
        }
        .prompt-zh {
            font-size: 16px;
            line-height: 1.8;
            color: #555;
            margin-bottom: 20px;
            padding: 10px;
            background: #f8f9fa;
            border-left: 4px solid #4CAF50;
        }
        .generated-image {
            width: 100%;
            max-width: 800px;
            display: block;
            margin: 20px auto;
            border-radius: 8px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        }
        .divider {
            height: 2px;
            background: linear-gradient(to right, #2196F3, #4CAF50);
            margin: 40px 0;
        }
        .summary {
            background: #e3f2fd;
            padding: 20px;
            border-radius: 8px;
            margin-bottom: 40px;
        }
    </style>
</head>
<body>
    <h1>🎨 FLUX.1-dev 位置理解能力测试报告</h1>
    
    <div class="summary">
        <p><strong>测试时间：</strong>2025-11-29</p>
        <p><strong>模型：</strong>FLUX.1-dev (Black Forest Labs)</p>
        <p><strong>测试数量：</strong>""" + str(len(results)) + """ 条</p>
        <p><strong>生成参数：</strong>28步, guidance_scale=3.5, 1024×1024</p>
    </div>
"""

for item in results:
    img_path = os.path.basename(item['image_path'])
    html += f"""
    <div class="test-item">
        <div class="item-header">
            <div class="item-id">#{item['id']:03d}</div>
            <div class="item-category">{item['category']}</div>
        </div>
        
        <div class="prompt-section">
            <div class="prompt-label">🇬🇧 English Prompt:</div>
            <div class="prompt-en">{item['prompt_en']}</div>
        </div>
        
        <div class="prompt-section">
            <div class="prompt-label">🇨🇳 中文翻译:</div>
            <div class="prompt-zh">{item['prompt_zh']}</div>
        </div>
        
        <img src="{img_path}" alt="Generated Image {item['id']}" class="generated-image">
    </div>
    
    <div class="divider"></div>
"""

html += """
</body>
</html>
"""

# 保存报告
report_path = os.path.join(OUTPUT_DIR, "report.html")
with open(report_path, 'w', encoding='utf-8') as f:
    f.write(html)

print(f"✅ 报告已生成: {report_path}")
print(f"📄 在浏览器中打开查看")
