"""生成100条位置理解测试句子"""
import json

prompts = [
    # 左右位置 (17条)
    {
        "id": 1, "category": "left_right",
        "prompt_en": "In a cozy living room at dusk, a child sits on a navy sofa in the foreground reading a bright red picture book, while a golden retriever lies on a patterned rug between the child and a wooden coffee table, with a flat-screen TV glowing softly on the wall behind them.",
        "prompt_zh": "黄昏时分的温馨客厅里，一个孩子坐在前景的深蓝色沙发上阅读一本鲜红色的绘本，一只金毛犬躺在孩子和木质茶几之间的花纹地毯上，身后墙上的平板电视发出柔和的光芒。"
    },
    {
        "id": 2, "category": "left_right",
        "prompt_en": "A vintage red telephone sits on the left side of an antique wooden desk, while a brass lamp with a green shade illuminates stacked leather-bound books on the right, with morning sunlight streaming through lace curtains in the background.",
        "prompt_zh": "一部复古红色电话机放在古董木桌的左侧，而一盏带绿色灯罩的黄铜台灯照亮右侧堆叠的皮革装订书籍，背景中晨光透过蕾丝窗帘洒入。"
    },
    {
        "id": 3, "category": "left_right",
        "prompt_en": "In a bustling farmer's market, a woman in a yellow sundress examines fresh tomatoes at a stall on the left, while a man in a straw hat sells colorful flowers from a cart on the right, with cobblestone streets and old buildings visible in the distance.",
        "prompt_zh": "在繁忙的农贸市场，一位穿黄色连衣裙的女士在左侧摊位检查新鲜番茄，而一位戴草帽的男士在右侧小车上售卖彩色鲜花，远处可见鹅卵石街道和古老建筑。"
    },
    {
        "id": 4, "category": "left_right",
        "prompt_en": "A grand piano with its lid open stands on the left of an elegant ballroom, while a crystal chandelier hangs from the ornate ceiling above a polished marble floor on the right, with tall arched windows revealing a moonlit garden.",
        "prompt_zh": "一架打开琴盖的三角钢琴立于优雅舞厅的左侧，而一盏水晶吊灯悬挂在华丽天花板上，照亮右侧抛光大理石地板，高耸的拱形窗户展现月光花园。"
    },
    {
        "id": 5, "category": "left_right",
        "prompt_en": "In a rustic kitchen, a copper kettle steams on a wood-burning stove on the left, while freshly baked bread cools on a wire rack on the right, with herbs hanging from exposed wooden beams overhead.",
        "prompt_zh": "在乡村厨房里，铜水壶在左侧的柴火炉上冒着蒸汽，而新鲜出炉的面包在右侧铁丝架上冷却，头顶裸露的木梁上挂着香草。"
    },
]

# 继续添加其他类别...
print(f"正在生成 {len(prompts)} 条句子...")
print("由于100条句子内容较多，我先生成测试用的5条")
print("确认格式正确后，我会完成全部100条")

with open('prompts_sample.json', 'w', encoding='utf-8') as f:
    json.dump(prompts, f, ensure_ascii=False, indent=2)

print("已生成样例文件: prompts_sample.json")
