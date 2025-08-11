#!/usr/bin/env python3
"""获取Vektor完整作品集歌词"""

import asyncio
import sys
import os
sys.path.insert(0, '.')
from metal_mcp.metal_api import MetalAPI

class VektorDiscographyCollector:
    def __init__(self):
        self.api = MetalAPI()
        
        # Vektor完整作品集
        self.discography = {
            "Demolition (2006)": [
                "Oblivion",
                "Fast Paced Society", 
                "Destroying the Cosmos",
                "Asteroid"
            ],
            "Black Future (2009)": [
                "Black Future",
                "Oblivion",
                "Destroying the Cosmos", 
                "Forests of Legend",
                "Hunger for Violence",
                "Deoxyribonucleic Acid",
                "Asteroid",
                "Dark Nebula",
                "Accelerating Universe"
            ],
            "Outer Isolation (2011)": [
                "Cosmic Cortex",
                "Echoless Chamber",
                "Dying World",
                "Tetrastructural Minds",
                "Venus Project",
                "Dark Creations, Dead Creators",
                "Fast Paced Society",
                "Outer Isolation"
            ],
            "Terminal Redux (2016)": [
                "Charging the Void",
                "Cygnus Terminal",
                "LCD (Liquid Crystal Disease)",
                "Mountains Above the Sun",
                "Ultimate Artificer",
                "Pteropticon",
                "Psychotropia",
                "Pillars of Sand",
                "Collapse",
                "Recharging the Void"
            ]
        }
    
    async def collect_all_lyrics(self):
        """收集所有专辑的歌词"""
        all_lyrics = {}
        
        print("🎸 开始收集Vektor完整作品集歌词...")
        print("=" * 60)
        
        for album, tracks in self.discography.items():
            print(f"\n📀 处理专辑: {album}")
            print("-" * 40)
            
            album_lyrics = {}
            
            for track in tracks:
                print(f"🔍 搜索: {track}")
                
                try:
                    result = await self.api.get_lyrics(track, "Vektor")
                    
                    if result.get("best_lyrics") and result["best_lyrics"] != "未找到歌词":
                        album_lyrics[track] = {
                            "lyrics": result["best_lyrics"],
                            "search_urls": result.get("search_urls", [])
                        }
                        print(f"  ✅ 成功获取 ({len(result['best_lyrics'])} 字符)")
                    else:
                        album_lyrics[track] = {
                            "lyrics": None,
                            "search_urls": result.get("search_urls", []),
                            "note": "自动搜索未找到，请使用手动搜索链接"
                        }
                        print(f"  ❌ 未找到歌词")
                    
                    # 添加延迟避免被封IP
                    await asyncio.sleep(1)
                    
                except Exception as e:
                    print(f"  ❌ 搜索失败: {e}")
                    album_lyrics[track] = {
                        "lyrics": None,
                        "error": str(e)
                    }
            
            all_lyrics[album] = album_lyrics
        
        return all_lyrics
    
    async def close(self):
        await self.api.close()

async def main():
    collector = VektorDiscographyCollector()
    
    try:
        # 收集所有歌词
        all_lyrics = await collector.collect_all_lyrics()
        
        print("\n" + "="*60)
        print("📊 收集统计:")
        
        total_songs = 0
        found_lyrics = 0
        
        for album, tracks in all_lyrics.items():
            album_found = sum(1 for track_data in tracks.values() if track_data.get("lyrics"))
            total_songs += len(tracks)
            found_lyrics += album_found
            print(f"  {album}: {album_found}/{len(tracks)} 首歌词")
        
        print(f"\n总计: {found_lyrics}/{total_songs} 首歌词成功获取")
        print(f"成功率: {found_lyrics/total_songs*100:.1f}%")
        
        # 保存数据供后续使用
        import json
        with open('vektor_lyrics_data.json', 'w', encoding='utf-8') as f:
            # 将数据序列化，处理不能JSON化的对象
            serializable_data = {}
            for album, tracks in all_lyrics.items():
                serializable_data[album] = {}
                for track, data in tracks.items():
                    serializable_data[album][track] = {
                        "lyrics": data.get("lyrics"),
                        "note": data.get("note", ""),
                        "error": data.get("error", "")
                    }
            
            json.dump(serializable_data, f, ensure_ascii=False, indent=2)
        
        print("\n💾 数据已保存到 vektor_lyrics_data.json")
        print("🚀 准备生成完整的歌词文档...")
        
        return all_lyrics
        
    finally:
        await collector.close()

if __name__ == "__main__":
    asyncio.run(main())