"""测试 FLUX.1-dev 模型"""
import os
os.environ['HF_ENDPOINT'] = 'https://hf-mirror.com'
# 如果需要从 Hugging Face 下载模型，请设置环境变量：
# export HF_TOKEN=your_token_here

import torch
from diffusers import FluxPipeline
from datetime import datetime

MODEL_DIR = os.path.join(os.path.dirname(__file__), "models", "flux-dev")
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "outputs")

print("正在加载 FLUX.1-dev 模型...")

# 加载模型（从本地）
pipe = FluxPipeline.from_pretrained(
    MODEL_DIR,
    torch_dtype=torch.bfloat16,
    local_files_only=True
)
pipe = pipe.to("cuda")

print("✅ 模型加载完成！")

# 生成测试图片
prompt = "A majestic Chinese dragon soaring through clouds at sunset, highly detailed digital art, vibrant colors, epic composition"

print(f"正在生成图片: {prompt}")

image = pipe(
    prompt=prompt,
    height=1024,
    width=1024,
    guidance_scale=3.5,
    num_inference_steps=28,
    generator=torch.Generator("cuda").manual_seed(42)
).images[0]

# 保存
os.makedirs(OUTPUT_DIR, exist_ok=True)
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
output_path = os.path.join(OUTPUT_DIR, f"flux_test_{timestamp}.png")
image.save(output_path)

print(f"✅ 图片已保存: {output_path}")
