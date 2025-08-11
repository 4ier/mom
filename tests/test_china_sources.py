#!/usr/bin/env python3
"""测试国内音乐平台数据源"""

import asyncio
import json
import sys
import os

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from metal_mcp.china_sources import ChinaMusicSources
from metal_mcp.metal_api import MetalAPI

async def test_china_sources():
    """测试国内数据源功能"""
    china_sources = ChinaMusicSources()
    metal_api = MetalAPI()
    
    print("🎵 测试国内音乐平台数据源")
    print("=" * 60)
    
    # 测试网易云音乐搜索
    print("\n1. 测试网易云音乐搜索 - Metallica")
    try:
        result = await china_sources.search_netease_music("Metallica")
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except Exception as e:
        print(f"网易云搜索测试失败: {e}")
        print("提示: 请确保NeteaseCloudMusicApi在localhost:3000运行")
    
    # 测试QQ音乐搜索
    print("\n2. 测试QQ音乐搜索 - Metallica")
    try:
        result = await china_sources.search_qq_music("Metallica")
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except Exception as e:
        print(f"QQ音乐搜索测试失败: {e}")
    
    # 测试豆瓣音乐人搜索
    print("\n3. 测试豆瓣音乐人搜索 - Metallica")
    try:
        result = await china_sources.get_douban_music_info("Metallica")
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except Exception as e:
        print(f"豆瓣搜索测试失败: {e}")
    
    # 测试国内演出信息搜索
    print("\n4. 测试国内演出信息搜索 - Metallica")
    try:
        result = await china_sources.search_concert_china("Metallica", "北京")
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except Exception as e:
        print(f"演出信息搜索测试失败: {e}")
    
    # 测试集成的API
    print("\n5. 测试集成API - 搜索国内平台")
    try:
        result = await metal_api.search_china_platforms("Metallica")
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except Exception as e:
        print(f"集成API测试失败: {e}")
    
    # 测试增强的歌词搜索
    print("\n6. 测试增强歌词搜索 - Enter Sandman")
    try:
        result = await metal_api.get_lyrics("Enter Sandman", "Metallica")
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except Exception as e:
        print(f"歌词搜索测试失败: {e}")
    
    await china_sources.close()
    await metal_api.close()
    print("\n✅ 测试完成!")

async def test_specific_platform():
    """测试特定平台功能"""
    china_sources = ChinaMusicSources()
    
    print("\n🔍 测试特定平台功能")
    print("=" * 40)
    
    # 测试网易云歌词获取（需要歌曲ID）
    print("\n测试网易云歌词获取功能...")
    try:
        # 这里使用一个示例歌曲ID，实际使用时需要先搜索获取
        lyrics_result = await china_sources.get_netease_lyrics("123456")
        print("歌词获取功能已实现，等待真实歌曲ID测试")
    except Exception as e:
        print(f"歌词获取功能测试: {e}")
    
    await china_sources.close()

if __name__ == "__main__":
    print("开始测试国内音乐平台数据源...")
    print("注意: 某些功能需要额外的服务运行（如NeteaseCloudMusicApi）")
    print()
    
    asyncio.run(test_china_sources())
    asyncio.run(test_specific_platform())