#!/bin/bash
# 检查FLUX批量生成进度

echo "==================================="
echo "FLUX 位置测试生成进度"
echo "==================================="
echo ""

# 检查进程
if ps aux | grep -v grep | grep "batch_generate.py" > /dev/null; then
    echo "✅ 生成进程运行中"
else
    echo "❌ 生成进程未运行"
fi

echo ""

# 统计已生成图片
TOTAL=100
GENERATED=$(ls outputs/position_test/*.png 2>/dev/null | wc -l)
PERCENT=$((GENERATED * 100 / TOTAL))

echo "📊 进度: $GENERATED / $TOTAL ($PERCENT%)"
echo ""

# 显示最新生成
if [ $GENERATED -gt 0 ]; then
    echo "🎨 最新生成的5张:"
    ls -lht outputs/position_test/*.png 2>/dev/null | head -5 | awk '{print "   ", $9, "-", $6, $7, $8}'
fi

echo ""

# 显示最新日志
echo "📝 最新日志 (最后10行):"
tail -10 generation.log 2>/dev/null | sed 's/^/   /'

echo ""
echo "==================================="
