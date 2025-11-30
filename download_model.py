"""
下载 FLUX.1-schnell 文生图模型
适用于 NVIDIA A100 80GB GPU
"""

import os
from diffusers import StableDiffusionXLPipeline
import torch

# 模型保存路径
MODEL_DIR = os.path.join(os.path.dirname(__file__), "models", "sdxl-base")

def download_sdxl_model():
    """下载 Stable Diffusion XL 模型到本地"""
    print("开始下载 Stable Diffusion XL 模型...")
    print(f"模型将保存到: {MODEL_DIR}")
    
    # 创建目录
    os.makedirs(MODEL_DIR, exist_ok=True)
    
    # 下载模型
    pipe = StableDiffusionXLPipeline.from_pretrained(
        "stabilityai/stable-diffusion-xl-base-1.0",
        torch_dtype=torch.float16,
        use_safetensors=True,
        variant="fp16"
    )
    
    # 保存到本地
    pipe.save_pretrained(MODEL_DIR)
    
    print(f"✅ 模型下载完成！保存在: {MODEL_DIR}")
    return MODEL_DIR

if __name__ == "__main__":
    download_sdxl_model()
