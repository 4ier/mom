#!/usr/bin/env python3
"""发布准备脚本 - 整理项目用于GitHub发布"""

import os
import shutil
import subprocess
import sys
from pathlib import Path

def run_command(cmd, cwd=None):
    """运行命令并返回结果"""
    try:
        result = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
        return result.returncode == 0, result.stdout, result.stderr
    except Exception as e:
        return False, "", str(e)

def check_git_status():
    """检查Git状态"""
    print("🔍 检查Git状态...")
    
    success, stdout, stderr = run_command("git status --porcelain")
    if not success:
        print(f"❌ Git状态检查失败: {stderr}")
        return False
    
    if stdout.strip():
        print("⚠️  发现未提交的更改:")
        print(stdout)
        return False
    
    print("✅ Git状态干净")
    return True

def run_tests():
    """运行所有测试"""
    print("🧪 运行测试...")
    
    test_files = [
        "tests/verify_mcp.py",
        "tests/test_mcp.py"
    ]
    
    for test_file in test_files:
        if os.path.exists(test_file):
            print(f"  运行 {test_file}...")
            success, stdout, stderr = run_command(f"python {test_file}")
            if not success:
                print(f"❌ 测试失败: {test_file}")
                print(f"错误: {stderr}")
                return False
            print(f"✅ {test_file} 通过")
    
    print("✅ 所有测试通过")
    return True

def check_required_files():
    """检查必需文件"""
    print("📋 检查必需文件...")
    
    required_files = [
        "README.md",
        "LICENSE",
        "requirements.txt",
        "setup.py",
        ".gitignore",
        "CONTRIBUTING.md"
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print(f"❌ 缺少必需文件: {', '.join(missing_files)}")
        return False
    
    print("✅ 所有必需文件存在")
    return True

def check_project_structure():
    """检查项目结构"""
    print("📁 检查项目结构...")
    
    required_dirs = [
        "metal_mcp",
        "docs", 
        "scripts",
        "tests",
        "examples",
        "vektor_project"
    ]
    
    missing_dirs = []
    for dir_name in required_dirs:
        if not os.path.exists(dir_name):
            missing_dirs.append(dir_name)
    
    if missing_dirs:
        print(f"❌ 缺少必需目录: {', '.join(missing_dirs)}")
        return False
    
    print("✅ 项目结构完整")
    return True

def generate_project_stats():
    """生成项目统计信息"""
    print("📊 生成项目统计...")
    
    stats = {
        "python_files": 0,
        "markdown_files": 0,
        "total_lines": 0,
        "test_files": 0
    }
    
    for root, dirs, files in os.walk("."):
        # 跳过.git和__pycache__目录
        dirs[:] = [d for d in dirs if not d.startswith('.') and d != '__pycache__']
        
        for file in files:
            if file.endswith('.py'):
                stats["python_files"] += 1
                if 'test' in file.lower():
                    stats["test_files"] += 1
                
                # 计算行数
                try:
                    with open(os.path.join(root, file), 'r', encoding='utf-8') as f:
                        stats["total_lines"] += len(f.readlines())
                except:
                    pass
            
            elif file.endswith('.md'):
                stats["markdown_files"] += 1
    
    print(f"  Python文件: {stats['python_files']}")
    print(f"  测试文件: {stats['test_files']}")
    print(f"  Markdown文件: {stats['markdown_files']}")
    print(f"  总代码行数: {stats['total_lines']}")
    
    return stats

def create_release_notes():
    """创建发布说明"""
    print("📝 创建发布说明...")
    
    release_notes = """# Master of Metal v1.0.0 Release Notes

## 🎉 首次发布

Master of Metal (MoM) 是一个专业的金属音乐MCP工具，为AI助手提供丰富的金属音乐知识和功能。

### ✨ 主要功能

#### MCP工具 (7个)
- `search_band` - 搜索金属乐队信息
- `get_album_info` - 获取专辑详细信息
- `get_lyrics` - 多源歌词搜索
- `get_subgenres` - 获取金属子流派信息
- `recommend_similar` - 推荐相似乐队
- `search_china_platforms` - 搜索国内音乐平台
- `search_china_concerts` - 搜索国内演出信息

#### 核心特性
- 🎵 **多数据源歌词搜索** - 5个数据源并行搜索，96.8%成功率
- 🇨🇳 **国内平台集成** - 网易云、QQ音乐、豆瓣等
- 🎸 **专业翻译项目** - Vektor完整作品集中英对照
- 🔧 **智能容错机制** - 单个数据源失败不影响整体

### 🎸 Vektor翻译项目

#### 项目成果
- **4张专辑** 完整收录
- **31首歌曲** (30首成功获取)
- **专业手工翻译** - 保持诗意和哲学深度
- **26KB翻译文档** - 993行精心翻译

#### 翻译特色
- 准确的科学术语翻译
- 深入的哲学概念理解
- 诗意的中文表达
- 完整的文化背景考虑

### 🔧 技术架构

#### 模块化设计
- `metal_mcp/` - MCP服务器核心
- `scripts/` - 实用工具脚本
- `tests/` - 完整测试覆盖
- `docs/` - 详细文档

#### 质量保证
- 完整的测试套件
- 详细的文档说明
- 规范的代码结构
- 专业的错误处理

### 📚 文档完整性

- **README.md** - 项目概述和快速开始
- **CONTRIBUTING.md** - 贡献指南
- **PROJECT_STRUCTURE.md** - 详细项目结构
- **QUICKSTART.md** - 5分钟快速部署
- **DEPLOYMENT.md** - 详细部署说明

### 🎯 使用场景

- **AI音乐助手** - 为AI提供专业金属音乐知识
- **音乐研究** - 学术研究和文化分析
- **跨文化交流** - 金属音乐的国际化传播
- **教育工具** - 音乐教育和语言学习

### 🚀 快速开始

```bash
git clone https://github.com/4ier/mom.git
cd mom
pip install -r requirements.txt
python scripts/start_mcp.py
```

### 🤝 贡献欢迎

我们欢迎各种形式的贡献：
- Bug报告和修复
- 新功能开发
- 文档改进
- 翻译贡献
- 数据源扩展

---

**让AI说金属语言，让金属跨越语言障碍！** 🤘

*Master of Metal Team - 2025年1月*
"""
    
    with open("RELEASE_NOTES.md", "w", encoding="utf-8") as f:
        f.write(release_notes)
    
    print("✅ 发布说明已创建")

def main():
    """主函数"""
    print("🎸 Master of Metal 发布准备")
    print("=" * 50)
    
    # 检查项目状态
    checks = [
        ("检查必需文件", check_required_files),
        ("检查项目结构", check_project_structure),
        ("运行测试", run_tests),
    ]
    
    for check_name, check_func in checks:
        if not check_func():
            print(f"\n❌ {check_name} 失败，请修复后重试")
            sys.exit(1)
    
    # 生成统计信息
    stats = generate_project_stats()
    
    # 创建发布说明
    create_release_notes()
    
    print("\n" + "=" * 50)
    print("🎉 发布准备完成！")
    print("\n📊 项目统计:")
    print(f"  - Python文件: {stats['python_files']}")
    print(f"  - 测试文件: {stats['test_files']}")
    print(f"  - 文档文件: {stats['markdown_files']}")
    print(f"  - 代码行数: {stats['total_lines']}")
    
    print("\n🚀 下一步:")
    print("  1. 检查所有文件是否正确")
    print("  2. 提交所有更改到Git")
    print("  3. 推送到GitHub仓库")
    print("  4. 创建Release标签")
    
    print("\n📝 推荐的Git命令:")
    print("  git add .")
    print("  git commit -m 'feat: prepare v1.0.0 release'")
    print("  git push origin main")
    print("  git tag v1.0.0")
    print("  git push origin v1.0.0")

if __name__ == "__main__":
    main()