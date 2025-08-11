# Master of Metal 部署指南

## 数据源集成方案

### 1. 网易云音乐集成

#### 方案A: 使用第三方API（推荐）

1. 部署 NeteaseCloudMusicApi
```bash
git clone https://github.com/Binaryify/NeteaseCloudMusicApi.git
cd NeteaseCloudMusicApi
npm install
npm start
```

2. 默认运行在 `http://localhost:3000`

#### 方案B: 直接网页抓取
- 需要处理反爬虫机制
- 建议使用代理池
- 可能需要验证码处理

### 2. QQ音乐集成

#### 当前实现
- 使用QQ音乐的搜索接口
- 返回JSONP格式数据
- 需要处理跨域问题

#### 改进建议
- 集成QQ音乐开放平台API（需要企业认证）
- 使用代理服务器处理CORS

### 3. 演出信息集成

#### 秀动 (ShowStart)
```python
# 建议的集成方式
async def search_xiudong_advanced(self, artist: str):
    # 1. 使用selenium处理JavaScript渲染
    # 2. 配置代理池避免IP封禁
    # 3. 解析演出详情页面
    pass
```

#### 大麦 (Damai)
```python
# 建议的集成方式  
async def search_damai_advanced(self, artist: str):
    # 1. 模拟移动端访问
    # 2. 处理滑块验证
    # 3. 解析搜索结果
    pass
```

### 4. 推荐的技术栈

#### 反爬虫处理
```bash
pip install selenium
pip install undetected-chromedriver
pip install fake-useragent
```

#### 代理池
```bash
pip install requests[socks]
pip install aiohttp[speedups]
```

#### 数据存储
```bash
pip install redis
pip install sqlite3  # Python内置
```

## 环境配置

### 1. 创建配置文件
```bash
cp .env.example .env
```

### 2. 配置API密钥
```env
# 网易云音乐API地址
NETEASE_API_BASE=http://localhost:3000

# 代理配置
HTTP_PROXY=http://proxy-server:port
HTTPS_PROXY=https://proxy-server:port

# Redis配置（用于缓存）
REDIS_URL=redis://localhost:6379

# 日志配置
LOG_LEVEL=INFO
```

### 3. 启动依赖服务

#### 启动网易云音乐API
```bash
cd NeteaseCloudMusicApi
npm start
```

#### 启动Redis（可选，用于缓存）
```bash
redis-server
```

## 部署步骤

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 测试连接
```bash
python test_china_sources.py
```

### 3. 启动MCP服务器
```bash
python start_mcp.py
```

### 4. 配置Kiro
```json
{
  "mcpServers": {
    "master-of-metal": {
      "command": "python",
      "args": ["start_mcp.py"],
      "cwd": "/path/to/master-of-metal",
      "env": {
        "NETEASE_API_BASE": "http://localhost:3000"
      },
      "disabled": false,
      "autoApprove": [
        "search_band",
        "get_album_info", 
        "get_lyrics",
        "get_subgenres",
        "recommend_similar",
        "search_china_platforms",
        "search_china_concerts"
      ]
    }
  }
}
```

## 法律合规建议

### 1. 数据使用
- 仅用于个人学习和研究
- 不用于商业用途
- 遵守各平台的服务条款

### 2. 访问频率
- 设置合理的请求间隔
- 使用缓存减少重复请求
- 避免对服务器造成压力

### 3. 数据存储
- 不长期存储版权内容
- 仅缓存必要的元数据
- 定期清理过期数据

## 性能优化

### 1. 缓存策略
```python
# Redis缓存示例
import redis
r = redis.Redis(host='localhost', port=6379, db=0)

async def cached_search(self, keyword: str):
    cache_key = f"search:{keyword}"
    cached = r.get(cache_key)
    if cached:
        return json.loads(cached)
    
    result = await self.actual_search(keyword)
    r.setex(cache_key, 3600, json.dumps(result))  # 缓存1小时
    return result
```

### 2. 并发控制
```python
import asyncio
from asyncio import Semaphore

class RateLimitedAPI:
    def __init__(self, max_concurrent=5):
        self.semaphore = Semaphore(max_concurrent)
    
    async def request(self, url):
        async with self.semaphore:
            await asyncio.sleep(0.1)  # 限制请求频率
            return await self.session.get(url)
```

## 故障排除

### 常见问题

1. **网易云API连接失败**
   - 检查NeteaseCloudMusicApi是否正常运行
   - 确认端口3000未被占用

2. **QQ音乐搜索失败**
   - 可能是接口变更，需要更新URL
   - 检查User-Agent是否被屏蔽

3. **演出信息获取失败**
   - 网站可能有反爬虫机制
   - 建议使用代理或降低请求频率

### 调试模式
```bash
LOG_LEVEL=DEBUG python start_mcp.py
```