"""下载 FLUX.1-dev 模型"""
import os
os.environ['HF_ENDPOINT'] = 'https://hf-mirror.com'

from diffusers import FluxPipeline
import torch

MODEL_DIR = os.path.join(os.path.dirname(__file__), "models", "flux-dev")

def download():
    print("开始下载 FLUX.1-dev 模型...")
    print(f"保存路径: {MODEL_DIR}")
    os.makedirs(MODEL_DIR, exist_ok=True)
    
    pipe = FluxPipeline.from_pretrained(
        "black-forest-labs/FLUX.1-dev",
        torch_dtype=torch.bfloat16,
        token=os.environ.get('HF_TOKEN')
    )
    pipe.save_pretrained(MODEL_DIR)
    print(f"✅ 模型下载完成！")

if __name__ == "__main__":
    download()
