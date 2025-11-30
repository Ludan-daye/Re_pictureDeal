"""
文字生成图像 - 交互式命令行工具
支持输入文字描述，生成对应图片
"""

import os
import sys
import argparse
import torch
from diffusers import StableDiffusionXLPipeline
from datetime import datetime

# 模型路径
MODEL_DIR = os.path.join(os.path.dirname(__file__), "models", "sdxl-base")
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "outputs")

# 全局 pipeline（避免重复加载）
_pipe = None

def load_model():
    """加载模型（只加载一次）"""
    global _pipe
    if _pipe is not None:
        return _pipe
    
    print("正在加载模型，请稍候...")
    
    if os.path.exists(MODEL_DIR) and os.listdir(MODEL_DIR):
        _pipe = StableDiffusionXLPipeline.from_pretrained(
            MODEL_DIR,
            torch_dtype=torch.float16,
            use_safetensors=True
        )
    else:
        print("本地模型不存在，从 HuggingFace 加载...")
        _pipe = StableDiffusionXLPipeline.from_pretrained(
            "stabilityai/stable-diffusion-xl-base-1.0",
            torch_dtype=torch.float16,
            use_safetensors=True,
            variant="fp16"
        )
    
    _pipe = _pipe.to("cuda")
    print("✅ 模型加载完成！\n")
    return _pipe

def generate(prompt: str, 
             negative_prompt: str = "",
             width: int = 1024, 
             height: int = 1024,
             steps: int = 30,
             guidance: float = 7.5,
             seed: int = None) -> str:
    """
    根据文字生成图片
    
    Args:
        prompt: 图片描述（英文效果最佳）
        negative_prompt: 不希望出现的内容
        width: 图片宽度
        height: 图片高度
        steps: 推理步数
        guidance: 引导强度
        seed: 随机种子（None 为随机）
    
    Returns:
        生成图片的路径
    """
    pipe = load_model()
    
    # 创建输出目录
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    # 设置随机种子
    if seed is None:
        seed = torch.randint(0, 2**32, (1,)).item()
    generator = torch.Generator("cuda").manual_seed(seed)
    
    print(f"🎨 正在生成图片...")
    print(f"   Prompt: {prompt[:80]}{'...' if len(prompt) > 80 else ''}")
    print(f"   Seed: {seed}")
    
    image = pipe(
        prompt=prompt,
        negative_prompt=negative_prompt if negative_prompt else None,
        width=width,
        height=height,
        num_inference_steps=steps,
        guidance_scale=guidance,
        generator=generator
    ).images[0]
    
    # 生成文件名
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_prompt = "".join(c if c.isalnum() or c in " -_" else "" for c in prompt[:30]).strip()
    safe_prompt = safe_prompt.replace(" ", "_")
    filename = f"{timestamp}_{safe_prompt}.png"
    output_path = os.path.join(OUTPUT_DIR, filename)
    
    image.save(output_path)
    print(f"✅ 图片已保存: {output_path}\n")
    
    return output_path

def interactive_mode():
    """交互模式 - 持续接收输入"""
    print("=" * 60)
    print("       文字生成图像 (Stable Diffusion XL)")
    print("=" * 60)
    print("输入文字描述来生成图片，输入 'quit' 或 'exit' 退出")
    print("提示：英文描述效果更好")
    print("-" * 60)
    
    # 预加载模型
    load_model()
    
    while True:
        try:
            prompt = input("\n📝 请输入图片描述: ").strip()
            
            if not prompt:
                print("⚠️  请输入有效的描述")
                continue
                
            if prompt.lower() in ['quit', 'exit', 'q']:
                print("👋 再见！")
                break
            
            # 可选：输入负面提示词
            neg = input("📝 不希望出现的内容（可跳过直接回车）: ").strip()
            
            generate(prompt, negative_prompt=neg)
            
        except KeyboardInterrupt:
            print("\n👋 再见！")
            break
        except Exception as e:
            print(f"❌ 生成失败: {e}")

def main():
    parser = argparse.ArgumentParser(description="文字生成图像工具")
    parser.add_argument("prompt", nargs="?", help="图片描述文字")
    parser.add_argument("-n", "--negative", default="", help="不希望出现的内容")
    parser.add_argument("-W", "--width", type=int, default=1024, help="图片宽度")
    parser.add_argument("-H", "--height", type=int, default=1024, help="图片高度")
    parser.add_argument("-s", "--steps", type=int, default=30, help="推理步数")
    parser.add_argument("-g", "--guidance", type=float, default=7.5, help="引导强度")
    parser.add_argument("--seed", type=int, default=None, help="随机种子")
    parser.add_argument("-i", "--interactive", action="store_true", help="交互模式")
    
    args = parser.parse_args()
    
    if args.interactive or args.prompt is None:
        interactive_mode()
    else:
        generate(
            prompt=args.prompt,
            negative_prompt=args.negative,
            width=args.width,
            height=args.height,
            steps=args.steps,
            guidance=args.guidance,
            seed=args.seed
        )

if __name__ == "__main__":
    main()
