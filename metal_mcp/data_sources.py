"""金属音乐数据源集成模块"""

import asyncio
import httpx
import json
import logging
from typing import Dict, List, Optional, Any
from bs4 import BeautifulSoup
import re

logger = logging.getLogger(__name__)

class MusicDataSources:
    """音乐数据源集成类"""
    
    def __init__(self):
        self.session = httpx.AsyncClient(
            timeout=30.0,
            headers={
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
            }
        )
    
    async def search_lyrics_multiple_sources(self, song_title: str, artist: str) -> Dict[str, Any]:
        """从多个数据源搜索歌词"""
        results = {
            "song_title": song_title,
            "artist": artist,
            "sources": {},
            "best_match": None
        }
        
        # 尝试多个数据源
        sources = [
            ("genius", self._search_genius_lyrics),
            ("azlyrics", self._search_azlyrics),
            ("musixmatch", self._search_musixmatch),
            ("local_db", self._search_local_lyrics)
        ]
        
        for source_name, search_func in sources:
            try:
                lyrics = await search_func(song_title, artist)
                if lyrics:
                    results["sources"][source_name] = {
                        "lyrics": lyrics,
                        "confidence": self._calculate_confidence(lyrics, song_title, artist)
                    }
            except Exception as e:
                logger.warning(f"搜索 {source_name} 失败: {e}")
                results["sources"][source_name] = {"error": str(e)}
        
        # 选择最佳匹配
        if results["sources"]:
            best_source = max(
                results["sources"].items(),
                key=lambda x: x[1].get("confidence", 0) if "lyrics" in x[1] else 0
            )
            if best_source[1].get("lyrics"):
                results["best_match"] = {
                    "source": best_source[0],
                    "lyrics": best_source[1]["lyrics"]
                }
        
        return results
    
    async def search_concert_info(self, artist: str, city: str = None) -> Dict[str, Any]:
        """搜索演出信息"""
        results = {
            "artist": artist,
            "city": city,
            "concerts": [],
            "sources": {}
        }
        
        # 尝试多个演出信息源
        sources = [
            ("songkick", self._search_songkick_concerts),
            ("bandsintown", self._search_bandsintown),
            ("local_venues", self._search_local_venues)
        ]
        
        for source_name, search_func in sources:
            try:
                concerts = await search_func(artist, city)
                if concerts:
                    results["sources"][source_name] = concerts
                    results["concerts"].extend(concerts)
            except Exception as e:
                logger.warning(f"搜索演出信息 {source_name} 失败: {e}")
        
        # 去重和排序
        results["concerts"] = self._deduplicate_concerts(results["concerts"])
        
        return results
    
    async def get_band_social_media(self, band_name: str) -> Dict[str, Any]:
        """获取乐队社交媒体信息"""
        return {
            "band_name": band_name,
            "social_links": await self._search_social_links(band_name),
            "recent_posts": await self._get_recent_posts(band_name)
        }
    
    # 私有方法 - 各数据源的具体实现
    
    async def _search_genius_lyrics(self, song_title: str, artist: str) -> Optional[str]:
        """从Genius搜索歌词"""
        try:
            # 这里可以集成Genius API
            # 目前返回模拟数据
            return f"[Genius] {song_title} by {artist} 的歌词正在获取中..."
        except Exception as e:
            logger.error(f"Genius搜索失败: {e}")
            return None
    
    async def _search_azlyrics(self, song_title: str, artist: str) -> Optional[str]:
        """从AZLyrics搜索歌词"""
        try:
            # 网页抓取实现
            clean_artist = re.sub(r'[^a-zA-Z0-9]', '', artist.lower())
            clean_song = re.sub(r'[^a-zA-Z0-9]', '', song_title.lower())
            
            url = f"https://www.azlyrics.com/lyrics/{clean_artist}/{clean_song}.html"
            response = await self.session.get(url)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                lyrics_div = soup.find('div', class_='lyrics')
                if lyrics_div:
                    return lyrics_div.get_text(strip=True)
            
            return None
        except Exception as e:
            logger.error(f"AZLyrics搜索失败: {e}")
            return None
    
    async def _search_musixmatch(self, song_title: str, artist: str) -> Optional[str]:
        """从Musixmatch搜索歌词"""
        # 可以集成Musixmatch API
        return f"[Musixmatch] {song_title} by {artist} 的歌词搜索功能开发中..."
    
    async def _search_local_lyrics(self, song_title: str, artist: str) -> Optional[str]:
        """从本地数据库搜索歌词"""
        # 这里可以集成本地歌词数据库
        return None
    
    async def _search_songkick_concerts(self, artist: str, city: str = None) -> List[Dict]:
        """从Songkick搜索演出信息"""
        try:
            # 可以集成Songkick API
            return [
                {
                    "venue": "示例场馆",
                    "date": "2024-12-01",
                    "city": city or "北京",
                    "source": "songkick"
                }
            ]
        except Exception:
            return []
    
    async def _search_bandsintown(self, artist: str, city: str = None) -> List[Dict]:
        """从Bandsintown搜索演出信息"""
        try:
            # 可以集成Bandsintown API
            return []
        except Exception:
            return []
    
    async def _search_local_venues(self, artist: str, city: str = None) -> List[Dict]:
        """搜索本地场馆信息"""
        # 这里可以集成秀动、大麦等平台的数据
        local_concerts = []
        
        if city in ["北京", "上海", "广州", "深圳"]:
            local_concerts.append({
                "venue": f"{city}某音乐厅",
                "date": "待定",
                "city": city,
                "source": "local_venues",
                "ticket_platform": "秀动/大麦"
            })
        
        return local_concerts
    
    async def _search_social_links(self, band_name: str) -> Dict[str, str]:
        """搜索乐队社交媒体链接"""
        return {
            "weibo": f"搜索微博 @{band_name}",
            "douban": f"豆瓣音乐人 {band_name}",
            "bilibili": f"B站 {band_name}官方账号"
        }
    
    async def _get_recent_posts(self, band_name: str) -> List[Dict]:
        """获取最近的社交媒体动态"""
        return [
            {
                "platform": "微博",
                "content": f"{band_name} 最新动态获取中...",
                "date": "2024-01-01"
            }
        ]
    
    def _calculate_confidence(self, lyrics: str, song_title: str, artist: str) -> float:
        """计算歌词匹配置信度"""
        if not lyrics or len(lyrics) < 50:
            return 0.1
        
        # 简单的置信度计算
        confidence = 0.5
        
        if song_title.lower() in lyrics.lower():
            confidence += 0.3
        if artist.lower() in lyrics.lower():
            confidence += 0.2
        
        return min(confidence, 1.0)
    
    def _deduplicate_concerts(self, concerts: List[Dict]) -> List[Dict]:
        """去重演出信息"""
        seen = set()
        unique_concerts = []
        
        for concert in concerts:
            key = (concert.get("venue", ""), concert.get("date", ""))
            if key not in seen:
                seen.add(key)
                unique_concerts.append(concert)
        
        return sorted(unique_concerts, key=lambda x: x.get("date", ""))
    
    async def close(self):
        """关闭HTTP会话"""
        await self.session.aclose()