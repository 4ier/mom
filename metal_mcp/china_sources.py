"""国内音乐平台数据源集成"""

import asyncio
import httpx
import json
import logging
from typing import Dict, List, Optional, Any
from bs4 import BeautifulSoup
import re

logger = logging.getLogger(__name__)

class ChinaMusicSources:
    """国内音乐平台数据源"""
    
    def __init__(self):
        self.session = httpx.AsyncClient(
            timeout=30.0,
            headers={
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
                'Referer': 'https://music.163.com/'
            }
        )
    
    async def search_netease_music(self, keyword: str, search_type: str = "song") -> Dict[str, Any]:
        """搜索网易云音乐（通过非官方接口）"""
        try:
            # 注意：这里使用的是第三方API，实际使用时需要部署NeteaseCloudMusicApi
            # GitHub: https://github.com/Binaryify/NeteaseCloudMusicApi
            
            api_base = "http://localhost:3000"  # 本地部署的网易云API
            
            if search_type == "song":
                url = f"{api_base}/search?keywords={keyword}&type=1"
            elif search_type == "artist":
                url = f"{api_base}/search?keywords={keyword}&type=100"
            elif search_type == "album":
                url = f"{api_base}/search?keywords={keyword}&type=10"
            
            response = await self.session.get(url)
            if response.status_code == 200:
                data = response.json()
                return self._format_netease_result(data, search_type)
            
            return {"error": "网易云音乐搜索失败"}
            
        except Exception as e:
            logger.error(f"网易云音乐搜索失败: {e}")
            return {"error": f"搜索失败: {str(e)}"}
    
    async def get_netease_lyrics(self, song_id: str) -> Dict[str, Any]:
        """获取网易云音乐歌词"""
        try:
            api_base = "http://localhost:3000"
            url = f"{api_base}/lyric?id={song_id}"
            
            response = await self.session.get(url)
            if response.status_code == 200:
                data = response.json()
                return {
                    "lyrics": data.get("lrc", {}).get("lyric", ""),
                    "translated_lyrics": data.get("tlyric", {}).get("lyric", ""),
                    "source": "netease"
                }
            
            return {"error": "歌词获取失败"}
            
        except Exception as e:
            logger.error(f"网易云歌词获取失败: {e}")
            return {"error": f"歌词获取失败: {str(e)}"}
    
    async def search_qq_music(self, keyword: str) -> Dict[str, Any]:
        """搜索QQ音乐（网页抓取方式）"""
        try:
            # QQ音乐搜索页面
            search_url = f"https://c.y.qq.com/soso/fcgi-bin/client_search_cp"
            params = {
                "ct": "24",
                "qqmusic_ver": "1298",
                "new_json": "1",
                "remoteplace": "txt.yqq.song",
                "searchid": "1",
                "t": "0",
                "aggr": "1",
                "cr": "1",
                "catZhida": "1",
                "lossless": "0",
                "flag_qc": "0",
                "p": "1",
                "n": "10",
                "w": keyword,
                "g_tk": "5381",
                "loginUin": "0",
                "hostUin": "0",
                "format": "json",
                "inCharset": "utf8",
                "outCharset": "utf-8",
                "notice": "0",
                "platform": "yqq.json",
                "needNewCode": "0"
            }
            
            response = await self.session.get(search_url, params=params)
            if response.status_code == 200:
                # QQ音乐返回的是JSONP格式，需要处理
                text = response.text
                if text.startswith("callback(") and text.endswith(")"):
                    json_str = text[9:-1]
                    data = json.loads(json_str)
                    return self._format_qq_result(data)
            
            return {"error": "QQ音乐搜索失败"}
            
        except Exception as e:
            logger.error(f"QQ音乐搜索失败: {e}")
            return {"error": f"搜索失败: {str(e)}"}
    
    async def search_concert_china(self, artist: str, city: str = None) -> Dict[str, Any]:
        """搜索国内演出信息"""
        results = {
            "artist": artist,
            "city": city,
            "concerts": [],
            "sources": {}
        }
        
        # 搜索秀动
        xiudong_concerts = await self._search_xiudong(artist, city)
        if xiudong_concerts:
            results["sources"]["xiudong"] = xiudong_concerts
            results["concerts"].extend(xiudong_concerts)
        
        # 搜索大麦
        damai_concerts = await self._search_damai(artist, city)
        if damai_concerts:
            results["sources"]["damai"] = damai_concerts
            results["concerts"].extend(damai_concerts)
        
        # 搜索摩天轮
        motianlu_concerts = await self._search_motianlu(artist, city)
        if motianlu_concerts:
            results["sources"]["motianlu"] = motianlu_concerts
            results["concerts"].extend(motianlu_concerts)
        
        return results
    
    async def get_douban_music_info(self, artist: str) -> Dict[str, Any]:
        """获取豆瓣音乐人信息"""
        try:
            search_url = f"https://www.douban.com/search?q={artist}&cat=1002"
            response = await self.session.get(search_url)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                # 解析豆瓣搜索结果
                results = soup.find_all('div', class_='result')
                
                if results:
                    first_result = results[0]
                    title_link = first_result.find('a', class_='title-text')
                    if title_link:
                        return {
                            "name": title_link.text.strip(),
                            "url": title_link.get('href'),
                            "source": "douban"
                        }
            
            return {"error": "豆瓣音乐人信息未找到"}
            
        except Exception as e:
            logger.error(f"豆瓣搜索失败: {e}")
            return {"error": f"搜索失败: {str(e)}"}
    
    # 私有方法
    
    def _format_netease_result(self, data: Dict, search_type: str) -> Dict[str, Any]:
        """格式化网易云音乐搜索结果"""
        if search_type == "song" and "result" in data and "songs" in data["result"]:
            songs = data["result"]["songs"]
            return {
                "source": "netease",
                "type": "songs",
                "count": len(songs),
                "items": [
                    {
                        "id": song.get("id"),
                        "name": song.get("name"),
                        "artists": [ar.get("name") for ar in song.get("ar", [])],
                        "album": song.get("al", {}).get("name"),
                        "duration": song.get("dt", 0) // 1000
                    }
                    for song in songs[:10]  # 限制返回数量
                ]
            }
        
        return {"source": "netease", "error": "未找到结果"}
    
    def _format_qq_result(self, data: Dict) -> Dict[str, Any]:
        """格式化QQ音乐搜索结果"""
        if "data" in data and "song" in data["data"] and "list" in data["data"]["song"]:
            songs = data["data"]["song"]["list"]
            return {
                "source": "qq_music",
                "type": "songs",
                "count": len(songs),
                "items": [
                    {
                        "id": song.get("songmid"),
                        "name": song.get("songname"),
                        "artists": [singer.get("name") for singer in song.get("singer", [])],
                        "album": song.get("albumname"),
                        "duration": song.get("interval", 0)
                    }
                    for song in songs[:10]
                ]
            }
        
        return {"source": "qq_music", "error": "未找到结果"}
    
    async def _search_xiudong(self, artist: str, city: str = None) -> List[Dict]:
        """搜索秀动演出信息"""
        try:
            # 秀动网页搜索（需要处理反爬虫）
            search_url = f"https://www.showstart.com/search?keyword={artist}"
            
            # 这里需要更复杂的反爬虫处理
            # 实际项目中建议使用代理池或者selenium
            
            return [
                {
                    "platform": "秀动",
                    "title": f"{artist} 演出信息",
                    "venue": "待确认",
                    "date": "待公布",
                    "city": city or "多城市",
                    "status": "搜索功能开发中",
                    "url": search_url
                }
            ]
            
        except Exception as e:
            logger.error(f"秀动搜索失败: {e}")
            return []
    
    async def _search_damai(self, artist: str, city: str = None) -> List[Dict]:
        """搜索大麦演出信息"""
        try:
            # 大麦网搜索
            search_url = f"https://search.damai.cn/search.htm?keyword={artist}"
            
            return [
                {
                    "platform": "大麦",
                    "title": f"{artist} 演出信息",
                    "venue": "待确认",
                    "date": "待公布", 
                    "city": city or "多城市",
                    "status": "搜索功能开发中",
                    "url": search_url
                }
            ]
            
        except Exception as e:
            logger.error(f"大麦搜索失败: {e}")
            return []
    
    async def _search_motianlu(self, artist: str, city: str = None) -> List[Dict]:
        """搜索摩天轮演出信息"""
        try:
            return [
                {
                    "platform": "摩天轮",
                    "title": f"{artist} 演出信息",
                    "venue": "待确认",
                    "date": "待公布",
                    "city": city or "多城市", 
                    "status": "搜索功能开发中"
                }
            ]
            
        except Exception as e:
            logger.error(f"摩天轮搜索失败: {e}")
            return []
    
    async def close(self):
        """关闭HTTP会话"""
        await self.session.aclose()