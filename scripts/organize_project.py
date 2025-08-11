#!/usr/bin/env python3
"""项目文件整理脚本"""

import os
import shutil
from pathlib import Path

def organize_project():
    """整理项目文件结构"""
    
    print("🗂️  开始整理项目文件结构...")
    
    # 定义目录结构
    directories = {
        'docs': [
            'README.md', 'QUICKSTART.md', 'DEPLOYMENT.md', 
            'LYRICS_SEARCH_IMPROVEMENT.md', 'examples.md'
        ],
        'scripts': [
            'start_mcp.py', 'get_vektor_complete_discography.py',
            'create_vektor_complete_lyrics_with_translation.py',
            'improve_vektor_translation.py', 'get_vektor_lyrics.py',
            'organize_project.py'
        ],
        'tests': [
            'test_mcp.py', 'test_china_sources.py', 
            'test_improved_lyrics.py', 'verify_mcp.py'
        ],
        'examples': [
            '.env.example', 'kiro-config-ready.json', 'kiro-mcp-config.json'
        ],
        'vektor_project': [
            'Vektor_Black_Future_Complete_Lyrics.md',
            'Vektor_Black_Future_Links.md',
            'Vektor_Black_Future_Lyrics.md',
            'Vektor_Complete_Discography_Lyrics_CN.md',
            'Vektor_Complete_Discography_Professional_CN.md',
            'VEKTOR_PROJECT_SUMMARY.md',
            'vektor_lyrics_data.json'
        ],
        'data': [],  # 空目录，用于存放数据文件
        'output': []  # 空目录，用于生成文件
    }
    
    # 创建目录
    for directory in directories.keys():
        Path(directory).mkdir(exist_ok=True)
        print(f"📁 创建/确认目录: {directory}/")
    
    # 移动文件
    moved_count = 0
    for target_dir, files in directories.items():
        for filename in files:
            if os.path.exists(filename):
                target_path = os.path.join(target_dir, filename)
                if not os.path.exists(target_path):
                    shutil.move(filename, target_path)
                    print(f"📄 移动: {filename} → {target_path}")
                    moved_count += 1
                else:
                    print(f"⚠️  已存在: {target_path}")
    
    print(f"\n✅ 整理完成！移动了 {moved_count} 个文件")
    
    # 显示最终结构
    print("\n📊 当前项目结构:")
    for root, dirs, files in os.walk('.'):
        # 跳过.git目录
        if '.git' in root:
            continue
        level = root.replace('.', '').count(os.sep)
        indent = ' ' * 2 * level
        print(f"{indent}📁 {os.path.basename(root)}/")
        subindent = ' ' * 2 * (level + 1)
        for file in files:
            if not file.startswith('.'):
                print(f"{subindent}📄 {file}")

def check_project_structure():
    """检查项目结构是否正确"""
    
    print("🔍 检查项目结构...")
    
    required_dirs = ['metal_mcp', 'docs', 'scripts', 'tests', 'examples', 'vektor_project']
    required_files = {
        '.': ['requirements.txt', 'setup.py', 'PROJECT_STRUCTURE.md', 'README.md'],
        'metal_mcp': ['__init__.py', 'server.py', 'metal_api.py'],
        'docs': ['README.md', 'QUICKSTART.md'],
        'scripts': ['start_mcp.py'],
        'tests': ['test_mcp.py', 'verify_mcp.py'],
        'examples': ['kiro-config-ready.json'],
        'vektor_project': ['VEKTOR_PROJECT_SUMMARY.md']
    }
    
    issues = []
    
    # 检查目录
    for directory in required_dirs:
        if not os.path.exists(directory):
            issues.append(f"❌ 缺少目录: {directory}/")
        else:
            print(f"✅ 目录存在: {directory}/")
    
    # 检查文件
    for directory, files in required_files.items():
        for filename in files:
            filepath = os.path.join(directory, filename) if directory != '.' else filename
            if not os.path.exists(filepath):
                issues.append(f"❌ 缺少文件: {filepath}")
            else:
                print(f"✅ 文件存在: {filepath}")
    
    if issues:
        print(f"\n⚠️  发现 {len(issues)} 个问题:")
        for issue in issues:
            print(f"  {issue}")
        return False
    else:
        print("\n🎉 项目结构检查通过！")
        return True

def main():
    """主函数"""
    print("🎸 Master of Metal 项目整理工具")
    print("=" * 50)
    
    # 检查当前结构
    if not check_project_structure():
        print("\n🔧 开始整理项目结构...")
        organize_project()
        print("\n🔍 重新检查项目结构...")
        check_project_structure()
    
    print("\n📋 整理完成！项目结构说明:")
    print("  - 查看 PROJECT_STRUCTURE.md 了解详细结构")
    print("  - 查看 README.md 了解项目概述")
    print("  - 查看 docs/QUICKSTART.md 快速开始")
    print("  - 查看 vektor_project/ 了解项目成果")

if __name__ == "__main__":
    main()