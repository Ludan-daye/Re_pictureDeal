"""批量生成位置测试图片"""
import os
import json
import torch
from diffusers import FluxPipeline
from datetime import datetime
from tqdm import tqdm

MODEL_DIR = "./models/flux-dev"
OUTPUT_DIR = "./outputs/position_test"
PROMPTS_FILE = "prompts_100_provided.json"  # 用户提供的高质量100条

# 创建输出目录
os.makedirs(OUTPUT_DIR, exist_ok=True)

print("正在加载 FLUX.1-dev 模型...")
pipe = FluxPipeline.from_pretrained(
    MODEL_DIR,
    torch_dtype=torch.bfloat16,
    local_files_only=True
)
pipe = pipe.to("cuda")
print("✅ 模型加载完成\n")

# 读取句子
with open(PROMPTS_FILE, 'r', encoding='utf-8') as f:
    prompts = json.load(f)

print(f"共 {len(prompts)} 条测试句子\n")

# 批量生成
results = []
for item in tqdm(prompts, desc="生成图片"):
    prompt_id = item['id']
    category = item['category']
    prompt_en = item['prompt_en']
    
    # 生成图片
    image = pipe(
        prompt=prompt_en,
        height=1024,
        width=1024,
        guidance_scale=3.5,
        num_inference_steps=28,
        generator=torch.Generator("cuda").manual_seed(42 + prompt_id)
    ).images[0]
    
    # 保存
    filename = f"{prompt_id:03d}_{category}.png"
    filepath = os.path.join(OUTPUT_DIR, filename)
    image.save(filepath)
    
    item['image_path'] = filepath
    results.append(item)
    
    tqdm.write(f"✅ 已生成: {filename}")

# 保存结果
with open(os.path.join(OUTPUT_DIR, 'results.json'), 'w', encoding='utf-8') as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print(f"\n✅ 全部完成！图片保存在: {OUTPUT_DIR}")
