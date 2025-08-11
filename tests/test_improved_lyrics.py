#!/usr/bin/env python3
"""测试改进的歌词搜索功能"""

import asyncio
import json
import sys
import os

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from metal_mcp.improved_lyrics import ImprovedLyricsSearch
from metal_mcp.metal_api import MetalAPI

async def test_improved_lyrics():
    """测试改进的歌词搜索"""
    print("🎵 测试改进的歌词搜索功能")
    print("=" * 60)
    
    # 测试歌曲列表
    test_songs = [
        ("Enter Sandman", "Metallica"),
        ("Black Future", "Vektor"),
        ("Master of Puppets", "Metallica"),
        ("Accelerating Universe", "Vektor")
    ]
    
    lyrics_search = ImprovedLyricsSearch()
    
    for song_title, artist in test_songs:
        print(f"\n🔍 搜索: {song_title} by {artist}")
        print("-" * 40)
        
        try:
            result = await lyrics_search.search_lyrics_comprehensive(song_title, artist)
            
            print(f"搜索状态: {'成功' if result.get('best_match') else '未找到歌词'}")
            
            # 显示搜索到的数据源
            if result.get("sources"):
                print("尝试的数据源:")
                for source, data in result["sources"].items():
                    if "error" in data:
                        print(f"  ❌ {source}: {data['error']}")
                    else:
                        print(f"  ✅ {source}: 找到歌词 ({len(data.get('lyrics', ''))} 字符)")
            
            # 显示最佳匹配
            if result.get("best_match"):
                best = result["best_match"]
                print(f"\n最佳匹配: {best['source']} (置信度: {best['confidence']})")
                lyrics_preview = best["lyrics"][:200] + "..." if len(best["lyrics"]) > 200 else best["lyrics"]
                print(f"歌词预览: {lyrics_preview}")
            
            # 显示搜索链接
            if result.get("search_urls"):
                print(f"\n手动搜索链接:")
                for url_info in result["search_urls"][:3]:  # 只显示前3个
                    print(f"  🔗 {url_info['name']}: {url_info['url']}")
            
        except Exception as e:
            print(f"❌ 搜索失败: {e}")
        
        print()
    
    await lyrics_search.close()

async def test_integrated_api():
    """测试集成到MCP API的歌词搜索"""
    print("\n🎸 测试集成的MCP API歌词搜索")
    print("=" * 60)
    
    api = MetalAPI()
    
    test_songs = [
        ("Enter Sandman", "Metallica"),
        ("Black Future", "Vektor")
    ]
    
    for song_title, artist in test_songs:
        print(f"\n🔍 MCP API搜索: {song_title} by {artist}")
        print("-" * 40)
        
        try:
            result = await api.get_lyrics(song_title, artist)
            
            print(f"状态: {result.get('status', 'unknown')}")
            
            if result.get("best_lyrics") and result["best_lyrics"] != "未找到歌词":
                lyrics_preview = result["best_lyrics"][:200] + "..." if len(result["best_lyrics"]) > 200 else result["best_lyrics"]
                print(f"歌词预览: {lyrics_preview}")
            else:
                print("未找到歌词")
            
            # 显示搜索链接
            if result.get("search_urls"):
                print("推荐手动搜索:")
                for url_info in result["search_urls"][:2]:
                    print(f"  🔗 {url_info['name']}: {url_info['description']}")
            
        except Exception as e:
            print(f"❌ API搜索失败: {e}")
    
    await api.close()

async def main():
    """主测试函数"""
    print("🚀 开始测试改进的歌词搜索系统")
    print("注意: 由于网站反爬虫机制，某些搜索可能失败")
    print("但系统会提供手动搜索链接作为备选方案\n")
    
    # 测试基础搜索功能
    await test_improved_lyrics()
    
    # 测试集成API
    await test_integrated_api()
    
    print("\n✅ 测试完成!")
    print("\n💡 改进要点:")
    print("1. 多数据源并行搜索")
    print("2. 智能置信度评估")
    print("3. 提供手动搜索链接")
    print("4. 更好的错误处理")

if __name__ == "__main__":
    asyncio.run(main())