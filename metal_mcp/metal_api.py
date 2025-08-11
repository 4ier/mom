"""金属音乐数据API接口"""

import asyncio
import httpx
import logging
from typing import Dict, List, Optional, Any
from bs4 import BeautifulSoup
import json

from .data_sources import MusicDataSources
from .china_sources import ChinaMusicSources
from .improved_lyrics import ImprovedLyricsSearch

logger = logging.getLogger(__name__)

class MetalAPI:
    """金属音乐数据API类"""
    
    def __init__(self):
        self.session = httpx.AsyncClient(
            timeout=30.0,
            headers={
                'User-Agent': 'Master-of-Metal-MCP/1.0'
            }
        )
        
        # 初始化数据源
        self.music_sources = MusicDataSources()
        self.china_sources = ChinaMusicSources()
        self.lyrics_search = ImprovedLyricsSearch()
        
        # 金属子流派数据库
        self.subgenres = {
            "death metal": {
                "description": "以极端的人声、快速的鼓点和重型吉他为特色",
                "characteristics": ["咆哮式人声", "快速双踏", "复杂吉他技巧", "黑暗主题"],
                "pioneers": ["Death", "Morbid Angel", "Cannibal Corpse"]
            },
            "black metal": {
                "description": "以尖锐人声、快速颤音和反宗教主题著称",
                "characteristics": ["尖叫式人声", "颤音吉他", "爆破鼓点", "大气营造"],
                "pioneers": ["Mayhem", "Burzum", "Darkthrone"]
            },
            "thrash metal": {
                "description": "快节奏、攻击性强的金属风格",
                "characteristics": ["快速节拍", "棕榈闷音", "攻击性人声", "社会批判主题"],
                "pioneers": ["Metallica", "Slayer", "Megadeth", "Anthrax"]
            },
            "power metal": {
                "description": "旋律性强、史诗感十足的金属风格",
                "characteristics": ["高音人声", "快速双踏", "键盘编排", "幻想主题"],
                "pioneers": ["Helloween", "Blind Guardian", "Stratovarius"]
            },
            "doom metal": {
                "description": "缓慢、沉重、忧郁的金属风格",
                "characteristics": ["慢节拍", "低沉吉他", "忧郁氛围", "绝望主题"],
                "pioneers": ["Black Sabbath", "Candlemass", "Saint Vitus"]
            }
        }
    
    async def search_band(self, band_name: str, include_members: bool = True) -> Dict[str, Any]:
        """搜索乐队信息"""
        try:
            # 这里可以集成多个数据源，如Metal Archives, Last.fm等
            result = {
                "band_name": band_name,
                "status": "搜索完成",
                "info": {}
            }
            
            # 模拟从Metal Archives获取数据
            band_info = await self._search_metal_archives(band_name)
            if band_info:
                result["info"].update(band_info)
            
            # 如果需要成员信息
            if include_members and band_info:
                members = await self._get_band_members(band_name)
                if members:
                    result["info"]["members"] = members
            
            return result
            
        except Exception as e:
            logger.error(f"搜索乐队失败 {band_name}: {e}")
            return {"error": f"搜索失败: {str(e)}"}
    
    async def get_album_info(self, album_name: str, band_name: Optional[str] = None) -> Dict[str, Any]:
        """获取专辑信息"""
        try:
            result = {
                "album_name": album_name,
                "band_name": band_name,
                "status": "搜索完成",
                "info": {}
            }
            
            # 搜索专辑信息
            album_info = await self._search_album_info(album_name, band_name)
            if album_info:
                result["info"].update(album_info)
            
            return result
            
        except Exception as e:
            logger.error(f"获取专辑信息失败 {album_name}: {e}")
            return {"error": f"获取专辑信息失败: {str(e)}"}
    
    async def get_lyrics(self, song_title: str, band_name: str) -> Dict[str, Any]:
        """获取歌词（使用改进的搜索系统）"""
        try:
            # 使用改进的歌词搜索
            lyrics_result = await self.lyrics_search.search_lyrics_comprehensive(song_title, band_name)
            
            # 同时尝试国内平台
            china_result = await self._search_china_lyrics(song_title, band_name)
            if china_result:
                lyrics_result["sources"]["china_platforms"] = china_result
            
            return {
                "song_title": song_title,
                "band_name": band_name,
                "status": "搜索完成",
                "lyrics_data": lyrics_result,
                "best_lyrics": lyrics_result.get("best_match", {}).get("lyrics", "未找到歌词"),
                "search_urls": lyrics_result.get("search_urls", []),
                "manual_search_tip": "如果自动搜索失败，请使用提供的搜索链接手动查找"
            }
            
        except Exception as e:
            logger.error(f"获取歌词失败 {song_title} by {band_name}: {e}")
            return {"error": f"获取歌词失败: {str(e)}"}
    
    async def get_subgenre_info(self, genre: str) -> Dict[str, Any]:
        """获取金属子流派信息"""
        genre_lower = genre.lower()
        
        if genre_lower in self.subgenres:
            return {
                "genre": genre,
                "status": "找到信息",
                "info": self.subgenres[genre_lower]
            }
        else:
            # 模糊匹配
            for key in self.subgenres.keys():
                if genre_lower in key or key in genre_lower:
                    return {
                        "genre": genre,
                        "matched_genre": key,
                        "status": "找到相似流派",
                        "info": self.subgenres[key]
                    }
            
            return {
                "genre": genre,
                "status": "未找到",
                "message": f"未找到关于 '{genre}' 的信息",
                "available_genres": list(self.subgenres.keys())
            }
    
    async def recommend_similar(self, band_name: str, limit: int = 5) -> Dict[str, Any]:
        """推荐相似乐队"""
        try:
            result = {
                "reference_band": band_name,
                "status": "推荐完成",
                "recommendations": []
            }
            
            # 这里可以基于风格、时期等因素推荐
            recommendations = await self._get_similar_bands(band_name, limit)
            result["recommendations"] = recommendations
            
            return result
            
        except Exception as e:
            logger.error(f"推荐相似乐队失败 {band_name}: {e}")
            return {"error": f"推荐失败: {str(e)}"}
    
    # 私有方法 - 实际的数据获取逻辑
    
    async def _search_metal_archives(self, band_name: str) -> Optional[Dict[str, Any]]:
        """从Metal Archives搜索乐队信息"""
        # 这里实现实际的Metal Archives API调用
        # 目前返回模拟数据
        return {
            "formed": "未知",
            "country": "未知", 
            "genre": "Metal",
            "status": "Active",
            "description": f"关于 {band_name} 的信息正在从Metal Archives获取..."
        }
    
    async def _get_band_members(self, band_name: str) -> List[Dict[str, str]]:
        """获取乐队成员信息"""
        # 模拟成员数据
        return [
            {"name": "成员信息", "role": "正在获取中..."}
        ]
    
    async def _search_album_info(self, album_name: str, band_name: Optional[str]) -> Optional[Dict[str, Any]]:
        """搜索专辑信息"""
        return {
            "release_date": "未知",
            "label": "未知",
            "genre": "Metal",
            "tracks": [],
            "description": f"专辑 {album_name} 的信息正在获取中..."
        }
    
    async def _search_lyrics(self, song_title: str, band_name: str) -> Optional[str]:
        """搜索歌词"""
        # 这里可以集成歌词API如Genius, AZLyrics等
        return f"歌词搜索功能正在开发中...\n歌曲: {song_title}\n乐队: {band_name}"
    
    async def _get_similar_bands(self, band_name: str, limit: int) -> List[Dict[str, str]]:
        """获取相似乐队推荐"""
        # 基于风格的简单推荐逻辑
        similar_bands = [
            {"name": "推荐乐队1", "reason": "相似风格"},
            {"name": "推荐乐队2", "reason": "同时期"},
            {"name": "推荐乐队3", "reason": "相同子流派"}
        ]
        return similar_bands[:limit]
    
    async def search_china_platforms(self, keyword: str, platform: str = "all") -> Dict[str, Any]:
        """搜索国内音乐平台"""
        try:
            results = {
                "keyword": keyword,
                "platform": platform,
                "results": {}
            }
            
            if platform in ["all", "netease"]:
                netease_result = await self.china_sources.search_netease_music(keyword)
                results["results"]["netease"] = netease_result
            
            if platform in ["all", "qq"]:
                qq_result = await self.china_sources.search_qq_music(keyword)
                results["results"]["qq_music"] = qq_result
            
            if platform in ["all", "douban"]:
                douban_result = await self.china_sources.get_douban_music_info(keyword)
                results["results"]["douban"] = douban_result
            
            return results
            
        except Exception as e:
            logger.error(f"搜索国内平台失败 {keyword}: {e}")
            return {"error": f"搜索失败: {str(e)}"}
    
    async def search_china_concerts(self, artist: str, city: str = None) -> Dict[str, Any]:
        """搜索国内演出信息"""
        try:
            return await self.china_sources.search_concert_china(artist, city)
        except Exception as e:
            logger.error(f"搜索国内演出失败 {artist}: {e}")
            return {"error": f"搜索失败: {str(e)}"}
    
    async def _search_china_lyrics(self, song_title: str, band_name: str) -> Optional[Dict[str, Any]]:
        """搜索国内平台歌词"""
        try:
            # 先搜索歌曲获取ID
            search_result = await self.china_sources.search_netease_music(f"{band_name} {song_title}")
            
            if "items" in search_result and search_result["items"]:
                song_id = search_result["items"][0].get("id")
                if song_id:
                    lyrics_result = await self.china_sources.get_netease_lyrics(str(song_id))
                    return lyrics_result
            
            return None
            
        except Exception as e:
            logger.error(f"搜索国内平台歌词失败: {e}")
            return None

    async def close(self):
        """关闭HTTP会话"""
        await self.session.aclose()
        await self.music_sources.close()
        await self.china_sources.close()
        await self.lyrics_search.close()