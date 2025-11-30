"""
使用 FLUX.1-schnell 模型生成图片
"""

import os
import torch
from diffusers import StableDiffusionXLPipeline
from datetime import datetime

# 模型路径
MODEL_DIR = os.path.join(os.path.dirname(__file__), "models", "sdxl-base")

def load_model():
    """加载模型"""
    print("正在加载模型...")
    
    # 检查本地模型是否存在
    if os.path.exists(MODEL_DIR) and os.listdir(MODEL_DIR):
        print(f"从本地加载: {MODEL_DIR}")
        pipe = StableDiffusionXLPipeline.from_pretrained(
            MODEL_DIR,
            torch_dtype=torch.float16,
            use_safetensors=True
        )
    else:
        print("从 HuggingFace 加载...")
        pipe = StableDiffusionXLPipeline.from_pretrained(
            "stabilityai/stable-diffusion-xl-base-1.0",
            torch_dtype=torch.float16,
            use_safetensors=True,
            variant="fp16"
        )
    
    pipe = pipe.to("cuda")
    print("✅ 模型加载完成")
    return pipe

def generate_image(prompt: str, output_path: str = None, 
                   width: int = 1024, height: int = 1024,
                   num_inference_steps: int = 30,
                   guidance_scale: float = 7.5):
    """
    根据文字生成图片
    
    Args:
        prompt: 文字描述（英文效果最佳）
        output_path: 输出图片路径，默认自动生成
        width: 图片宽度
        height: 图片高度
        num_inference_steps: 推理步数（SDXL 建议 30 步）
        guidance_scale: 引导强度（SDXL 建议 7.5）
    
    Returns:
        生成的图片路径
    """
    pipe = load_model()
    
    print(f"正在生成图片: {prompt}")
    
    image = pipe(
        prompt=prompt,
        width=width,
        height=height,
        num_inference_steps=num_inference_steps,
        guidance_scale=guidance_scale,
        generator=torch.Generator("cuda").manual_seed(42)
    ).images[0]
    
    # 生成输出路径
    if output_path is None:
        os.makedirs(os.path.join(os.path.dirname(__file__), "outputs"), exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = os.path.join(os.path.dirname(__file__), "outputs", f"image_{timestamp}.png")
    
    image.save(output_path)
    print(f"✅ 图片已保存到: {output_path}")
    
    return output_path

if __name__ == "__main__":
    # 示例：生成一张图片
    prompt = "A beautiful sunset over the ocean, digital art, highly detailed, vibrant colors"
    generate_image(prompt)
