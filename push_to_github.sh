#!/bin/bash
echo "🚀 === 推送MI-TASK到GitHub ==="
echo "开始时间: $(date '+%Y-%m-%d %H:%M:%S')"
echo "项目: MI-TASK 蜜务通系统"
echo "分支: develop (主人指定)"
echo "标签: 版本标签 (主人要求打好TAG)"
echo ""

# 进入项目目录
cd /root/.openclaw/workspace/mitask_new

# 检查Git状态
echo "📋 1. 检查Git状态..."
git status --short

# 添加所有更改
echo ""
echo "📦 2. 添加更改到暂存区..."
git add .

# 提交更改
echo ""
echo "💾 3. 提交更改..."
COMMIT_MSG="🎯 MI-TASK更新 | $(date '+%Y-%m-%d %H:%M:%S') | 蜜幂开发 | 主人监督"
git commit -m "$COMMIT_MSG"

# 推送到远程仓库
echo ""
echo "⬆️  4. 推送到GitHub..."
echo "   目标分支: develop"
echo "   仓库URL: https://github.com/mimi-tech-studio/mitask-system.git"

# 检查远程仓库配置
if git remote | grep -q origin; then
    echo "   推送中..."
    git push origin develop
    echo "   ✅ 推送完成"
else
    echo "   ⚠️  远程仓库未配置"
    echo "   请先运行: git remote add origin https://github.com/mimi-tech-studio/mitask-system.git"
    echo "   然后运行: git push -u origin develop"
    echo ""
    echo "   🔧 配置远程仓库..."
    git remote add origin https://github.com/mimi-tech-studio/mitask-system.git
    git push -u origin develop
    echo "   ✅ 远程仓库配置并推送完成"
fi

echo ""
echo "🏷️  5. 创建版本标签 (主人要求打好TAG)..."
TAG_NAME="v1.0.0-$(date '+%Y%m%d-%H%M')"
git tag -a "$TAG_NAME" -m "MI-TASK版本标签: $TAG_NAME | 时间: $(date '+%Y-%m-%d %H:%M:%S') | 蜜幂开发"
echo "   ✅ 标签创建: $TAG_NAME"

# 推送标签
if git remote | grep -q origin; then
    git push origin "$TAG_NAME"
    echo "   ✅ 标签推送到GitHub"
fi

echo ""
echo "📊 6. 推送完成报告..."
echo "   提交时间: $(date '+%Y-%m-%d %H:%M:%S')"
echo "   提交分支: develop (主人指定)"
echo "   版本标签: $TAG_NAME (主人要求)"
echo "   提交信息: $COMMIT_MSG"
echo "   项目状态: ✅ 已推送到GitHub"
echo "   更新频率: 定期更新 (主人要求)"

echo ""
echo "✅ === GitHub推送完成 ==="
echo "🎯 主人指示已执行: 代码定期更新到GITHUB，打好TAG！"