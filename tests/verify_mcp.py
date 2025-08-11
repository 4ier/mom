#!/usr/bin/env python3
"""验证MCP服务器功能"""

import asyncio
import sys
import os

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from metal_mcp.metal_api import MetalAPI

async def verify_mcp():
    """验证MCP功能"""
    print("🎸 验证Master of Metal MCP服务器")
    print("=" * 50)
    
    api = MetalAPI()
    
    # 测试基础功能
    print("\n✅ 测试基础功能...")
    
    # 测试子流派查询
    result = await api.get_subgenre_info("thrash metal")
    if "info" in result:
        print("✅ 子流派查询功能正常")
    
    # 测试乐队搜索
    result = await api.search_band("Metallica")
    if "info" in result:
        print("✅ 乐队搜索功能正常")
    
    # 测试歌词搜索
    result = await api.get_lyrics("Enter Sandman", "Metallica")
    if "lyrics_data" in result:
        print("✅ 歌词搜索功能正常")
    
    # 测试国内平台搜索
    result = await api.search_china_platforms("Metallica")
    if "results" in result:
        print("✅ 国内平台搜索功能正常")
    
    await api.close()
    
    print("\n🎯 MCP服务器验证完成！")
    print("📋 可用工具:")
    print("   - search_band: 搜索乐队信息")
    print("   - get_album_info: 获取专辑信息")
    print("   - get_lyrics: 搜索歌词")
    print("   - get_subgenres: 获取子流派信息")
    print("   - recommend_similar: 推荐相似乐队")
    print("   - search_china_platforms: 搜索国内平台")
    print("   - search_china_concerts: 搜索演出信息")
    
    print("\n🚀 现在可以在Kiro中使用了！")

if __name__ == "__main__":
    asyncio.run(verify_mcp())