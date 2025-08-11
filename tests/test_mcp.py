#!/usr/bin/env python3
"""测试Master of Metal MCP服务器"""

import asyncio
import json
import sys
import os

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from metal_mcp.metal_api import MetalAPI

async def test_metal_api():
    """测试金属音乐API功能"""
    api = MetalAPI()
    
    print("🎸 测试Master of Metal MCP工具")
    print("=" * 50)
    
    # 测试乐队搜索
    print("\n1. 测试乐队搜索 - Metallica")
    result = await api.search_band("Metallica")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    
    # 测试专辑信息
    print("\n2. 测试专辑信息 - Master of Puppets")
    result = await api.get_album_info("Master of Puppets", "Metallica")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    
    # 测试歌词搜索
    print("\n3. 测试歌词搜索 - Enter Sandman")
    result = await api.get_lyrics("Enter Sandman", "Metallica")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    
    # 测试子流派信息
    print("\n4. 测试子流派信息 - Thrash Metal")
    result = await api.get_subgenre_info("thrash metal")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    
    # 测试相似乐队推荐
    print("\n5. 测试相似乐队推荐 - Metallica")
    result = await api.recommend_similar("Metallica", 3)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    
    await api.close()
    print("\n✅ 测试完成!")

if __name__ == "__main__":
    asyncio.run(test_metal_api())