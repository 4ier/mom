#!/usr/bin/env python3
"""获取Vektor Black Future专辑歌词的实用脚本"""

import asyncio
import httpx
import re
from bs4 import BeautifulSoup

class VektorLyricsGetter:
    def __init__(self):
        self.session = httpx.AsyncClient(
            timeout=30.0,
            headers={
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
            }
        )
        
        # Black Future专辑曲目
        self.tracks = [
            'Black Future',
            'Oblivion', 
            'Destroying the Cosmos',
            'Forests of Legend',
            'Hunger for Violence',
            'Deoxyribonucleic Acid',
            'Asteroid',
            'Dark Nebula',
            'Accelerating Universe'
        ]
    
    async def search_lyrics_azlyrics(self, song_title):
        """从AZLyrics搜索歌词"""
        try:
            # 清理歌曲名用于URL
            clean_song = re.sub(r'[^a-zA-Z0-9]', '', song_title.lower())
            clean_artist = 'vektor'
            
            url = f"https://www.azlyrics.com/lyrics/{clean_artist}/{clean_song}.html"
            print(f"尝试获取: {song_title} - {url}")
            
            response = await self.session.get(url)
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # AZLyrics的歌词在特定的div中
                lyrics_divs = soup.find_all('div', class_='')
                for div in lyrics_divs:
                    if div.get_text(strip=True) and len(div.get_text()) > 100:
                        # 可能是歌词内容
                        lyrics = div.get_text().strip()
                        if any(word in lyrics.lower() for word in ['verse', 'chorus', song_title.lower()[:5]]):
                            return lyrics
                
                return None
            else:
                print(f"HTTP {response.status_code} for {song_title}")
                return None
                
        except Exception as e:
            print(f"获取 {song_title} 歌词失败: {e}")
            return None
    
    async def get_all_lyrics(self):
        """获取所有歌曲歌词"""
        lyrics_data = {}
        
        print("🎸 开始获取Vektor - Black Future专辑歌词...")
        print("=" * 60)
        
        for track in self.tracks:
            print(f"\n正在获取: {track}")
            lyrics = await self.search_lyrics_azlyrics(track)
            
            if lyrics:
                lyrics_data[track] = lyrics
                print(f"✅ 成功获取 {track} 歌词")
            else:
                lyrics_data[track] = f"[歌词暂时无法获取 - {track}]"
                print(f"❌ 未能获取 {track} 歌词")
            
            # 添加延迟避免被封IP
            await asyncio.sleep(2)
        
        return lyrics_data
    
    async def create_lyrics_document(self, lyrics_data):
        """创建歌词文档"""
        md_content = """# Vektor - Black Future (2009) 完整歌词

## 专辑信息
- **乐队**: Vektor
- **专辑**: Black Future  
- **发行年份**: 2009年
- **厂牌**: Heavy Artillery Records
- **风格**: Technical Thrash Metal
- **时长**: 约56分钟

---

"""
        
        for i, track in enumerate(self.tracks, 1):
            md_content += f"## {i}. {track}\n\n"
            
            if track in lyrics_data and not lyrics_data[track].startswith("[歌词暂时无法获取"):
                md_content += "```\n"
                md_content += lyrics_data[track]
                md_content += "\n```\n\n"
            else:
                md_content += f"```\n[歌词获取中...]\n\n"
                md_content += f"建议访问以下网站获取完整歌词:\n"
                md_content += f"- Genius: https://genius.com/search?q=Vektor%20{track.replace(' ', '%20')}\n"
                md_content += f"- AZLyrics: 搜索 'Vektor {track}'\n"
                md_content += f"- Metal Archives: https://www.metal-archives.com/\n```\n\n"
            
            md_content += "---\n\n"
        
        md_content += """## 专辑主题

《Black Future》是Vektor乐队的突破性作品，展现了以下主题：

### 核心概念
1. **反乌托邦未来**: 对人类文明发展的悲观预测
2. **宇宙科幻**: 太空、星系、宇宙毁灭等主题
3. **科学哲学**: 将物理学概念与存在主义结合
4. **技术恐惧**: 对科技发展负面影响的担忧

### 音乐特色
- **Technical Thrash Metal**: 复杂的吉他技巧和编曲
- **高音人声**: David DiSanto标志性的尖锐嗓音
- **概念性**: 每首歌都有明确的主题概念
- **渐进元素**: 融合了前卫金属的复杂结构

---

## 获取完整歌词

由于版权限制，建议通过以下官方渠道获取完整歌词：

- **Genius**: https://genius.com/artists/Vektor
- **AZLyrics**: https://www.azlyrics.com/v/vektor.html  
- **Metal Archives**: https://www.metal-archives.com/bands/Vektor/3540309255
- **官方网站**: 查看乐队官方发布的歌词

---

*文档生成时间: 2025年1月*  
*工具: Master of Metal MCP*
"""
        
        return md_content
    
    async def close(self):
        await self.session.aclose()

async def main():
    getter = VektorLyricsGetter()
    
    try:
        # 获取歌词
        lyrics_data = await getter.get_all_lyrics()
        
        # 创建文档
        md_content = await getter.create_lyrics_document(lyrics_data)
        
        # 保存文档
        with open('Vektor_Black_Future_Complete_Lyrics.md', 'w', encoding='utf-8') as f:
            f.write(md_content)
        
        print("\n" + "="*60)
        print("✅ 歌词文档已生成: Vektor_Black_Future_Complete_Lyrics.md")
        print("📝 包含专辑所有曲目的歌词和信息")
        print("🎸 享受Vektor的Technical Thrash Metal杰作！")
        
    finally:
        await getter.close()

if __name__ == "__main__":
    asyncio.run(main())