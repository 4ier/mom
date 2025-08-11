"""改进的歌词搜索模块"""

import asyncio
import httpx
import json
import logging
import re
from typing import Dict, List, Optional, Any
from bs4 import BeautifulSoup
import urllib.parse

logger = logging.getLogger(__name__)

class ImprovedLyricsSearch:
    """改进的歌词搜索类"""
    
    def __init__(self):
        self.session = httpx.AsyncClient(
            timeout=30.0,
            headers={
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
        )
    
    async def search_lyrics_comprehensive(self, song_title: str, artist: str) -> Dict[str, Any]:
        """综合搜索歌词"""
        results = {
            "song_title": song_title,
            "artist": artist,
            "sources": {},
            "best_match": None,
            "search_urls": []
        }
        
        # 尝试多个数据源
        search_methods = [
            ("genius_search", self._search_genius_web),
            ("lyrics_com", self._search_lyrics_com),
            ("songlyrics", self._search_songlyrics),
            ("metrolyrics", self._search_metrolyrics),
            ("google_search", self._search_google_lyrics)
        ]
        
        for source_name, search_func in search_methods:
            try:
                logger.info(f"尝试从 {source_name} 搜索歌词...")
                result = await search_func(song_title, artist)
                
                if result and result.get("lyrics"):
                    results["sources"][source_name] = result
                    logger.info(f"✅ {source_name} 搜索成功")
                else:
                    results["sources"][source_name] = {"error": "未找到歌词"}
                    logger.warning(f"❌ {source_name} 未找到歌词")
                    
            except Exception as e:
                logger.error(f"❌ {source_name} 搜索失败: {e}")
                results["sources"][source_name] = {"error": str(e)}
        
        # 生成搜索URL供手动查找
        results["search_urls"] = self._generate_search_urls(song_title, artist)
        
        # 选择最佳结果
        best_result = self._select_best_lyrics(results["sources"])
        if best_result:
            results["best_match"] = best_result
        
        return results
    
    async def _search_genius_web(self, song_title: str, artist: str) -> Optional[Dict[str, Any]]:
        """通过网页搜索Genius歌词"""
        try:
            # 构建搜索URL
            query = f"{artist} {song_title}".strip()
            search_url = f"https://genius.com/search?q={urllib.parse.quote(query)}"
            
            response = await self.session.get(search_url)
            if response.status_code != 200:
                return None
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 查找搜索结果中的第一个歌曲链接
            song_links = soup.find_all('a', class_='mini_card')
            if not song_links:
                # 尝试其他可能的类名
                song_links = soup.find_all('a', href=re.compile(r'/lyrics/'))
            
            if song_links:
                first_link = song_links[0]
                song_url = "https://genius.com" + first_link.get('href')
                
                # 获取歌词页面
                lyrics_response = await self.session.get(song_url)
                if lyrics_response.status_code == 200:
                    lyrics_soup = BeautifulSoup(lyrics_response.text, 'html.parser')
                    
                    # Genius的歌词通常在特定的div中
                    lyrics_containers = lyrics_soup.find_all('div', {'data-lyrics-container': 'true'})
                    if lyrics_containers:
                        lyrics_text = ""
                        for container in lyrics_containers:
                            lyrics_text += container.get_text(separator='\n', strip=True) + '\n'
                        
                        return {
                            "lyrics": lyrics_text.strip(),
                            "source_url": song_url,
                            "confidence": 0.9
                        }
            
            return None
            
        except Exception as e:
            logger.error(f"Genius网页搜索失败: {e}")
            return None
    
    async def _search_lyrics_com(self, song_title: str, artist: str) -> Optional[Dict[str, Any]]:
        """从Lyrics.com搜索歌词"""
        try:
            # 构建搜索URL
            query = f"{artist} {song_title}".strip()
            search_url = f"https://www.lyrics.com/lyrics/{urllib.parse.quote(query)}"
            
            response = await self.session.get(search_url)
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # 查找歌词内容
                lyrics_div = soup.find('pre', id='lyric-body-text')
                if lyrics_div:
                    return {
                        "lyrics": lyrics_div.get_text(strip=True),
                        "source_url": search_url,
                        "confidence": 0.8
                    }
            
            return None
            
        except Exception as e:
            logger.error(f"Lyrics.com搜索失败: {e}")
            return None
    
    async def _search_songlyrics(self, song_title: str, artist: str) -> Optional[Dict[str, Any]]:
        """从SongLyrics搜索歌词"""
        try:
            # 清理艺人名和歌曲名
            clean_artist = re.sub(r'[^a-zA-Z0-9\s]', '', artist).replace(' ', '-').lower()
            clean_song = re.sub(r'[^a-zA-Z0-9\s]', '', song_title).replace(' ', '-').lower()
            
            url = f"http://www.songlyrics.com/{clean_artist}/{clean_song}-lyrics/"
            
            response = await self.session.get(url)
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # SongLyrics的歌词通常在特定的div中
                lyrics_div = soup.find('p', id='songLyricsDiv')
                if lyrics_div:
                    return {
                        "lyrics": lyrics_div.get_text(strip=True),
                        "source_url": url,
                        "confidence": 0.7
                    }
            
            return None
            
        except Exception as e:
            logger.error(f"SongLyrics搜索失败: {e}")
            return None
    
    async def _search_metrolyrics(self, song_title: str, artist: str) -> Optional[Dict[str, Any]]:
        """从MetroLyrics搜索歌词"""
        try:
            # MetroLyrics已经关闭，但保留接口以备将来使用其他类似网站
            return None
            
        except Exception as e:
            logger.error(f"MetroLyrics搜索失败: {e}")
            return None
    
    async def _search_google_lyrics(self, song_title: str, artist: str) -> Optional[Dict[str, Any]]:
        """通过Google搜索歌词"""
        try:
            # 构建Google搜索查询
            query = f'"{artist}" "{song_title}" lyrics site:genius.com OR site:azlyrics.com'
            search_url = f"https://www.google.com/search?q={urllib.parse.quote(query)}"
            
            # 注意：这只是生成搜索URL，不实际抓取Google结果
            # 因为Google有严格的反爬虫机制
            return {
                "lyrics": None,
                "search_url": search_url,
                "confidence": 0.0,
                "note": "请手动访问此Google搜索链接"
            }
            
        except Exception as e:
            logger.error(f"Google搜索构建失败: {e}")
            return None
    
    def _generate_search_urls(self, song_title: str, artist: str) -> List[Dict[str, str]]:
        """生成各种搜索URL供手动查找"""
        query = f"{artist} {song_title}".strip()
        encoded_query = urllib.parse.quote(query)
        
        return [
            {
                "name": "Genius",
                "url": f"https://genius.com/search?q={encoded_query}",
                "description": "最推荐的歌词网站，有详细注释"
            },
            {
                "name": "AZLyrics", 
                "url": f"https://search.azlyrics.com/search.php?q={encoded_query}",
                "description": "老牌歌词网站，内容丰富"
            },
            {
                "name": "Lyrics.com",
                "url": f"https://www.lyrics.com/lyrics/{encoded_query}",
                "description": "综合性歌词数据库"
            },
            {
                "name": "Google搜索",
                "url": f"https://www.google.com/search?q={urllib.parse.quote(f'{query} lyrics')}",
                "description": "通过Google搜索各种歌词网站"
            },
            {
                "name": "YouTube",
                "url": f"https://www.youtube.com/results?search_query={encoded_query}+lyrics",
                "description": "查找带歌词的音乐视频"
            }
        ]
    
    def _select_best_lyrics(self, sources: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """选择最佳歌词结果"""
        valid_sources = []
        
        for source_name, result in sources.items():
            if isinstance(result, dict) and result.get("lyrics") and len(result["lyrics"]) > 50:
                valid_sources.append((source_name, result))
        
        if not valid_sources:
            return None
        
        # 按置信度排序
        valid_sources.sort(key=lambda x: x[1].get("confidence", 0), reverse=True)
        
        best_source_name, best_result = valid_sources[0]
        return {
            "source": best_source_name,
            "lyrics": best_result["lyrics"],
            "source_url": best_result.get("source_url", ""),
            "confidence": best_result.get("confidence", 0)
        }
    
    async def close(self):
        """关闭HTTP会话"""
        await self.session.aclose()