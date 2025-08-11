# Master of Metal 快速开始

## 🚀 5分钟快速部署

### 1. 克隆项目
```bash
git clone <your-repo-url>
cd master-of-metal
```

### 2. 安装依赖
```bash
pip install -r requirements.txt
```

### 3. 基础测试
```bash
python test_mcp.py
```

### 4. 配置Kiro
将以下配置添加到你的Kiro MCP配置文件：

```json
{
  "mcpServers": {
    "master-of-metal": {
      "command": "python",
      "args": ["start_mcp.py"],
      "cwd": "/path/to/master-of-metal",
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

### 5. 开始使用
在Kiro中询问：
```
请帮我查找Metallica乐队的信息，并推荐一些相似的乐队
```

## 🎵 国内平台增强功能

### 可选：部署网易云音乐API
```bash
# 克隆网易云API项目
git clone https://github.com/Binaryify/NeteaseCloudMusicApi.git
cd NeteaseCloudMusicApi

# 安装并启动
npm install
npm start
```

启动后，国内平台搜索功能将自动增强。

### 测试国内平台功能
```bash
python test_china_sources.py
```

## 📝 使用示例

### 基础查询
```
# 乐队信息
请介绍一下Metallica乐队

# 专辑信息  
我想了解Master of Puppets这张专辑

# 歌词搜索
帮我找Enter Sandman的歌词

# 流派介绍
请介绍Thrash Metal这个金属子流派

# 相似推荐
推荐一些和Metallica相似的乐队
```

### 国内平台查询
```
# 搜索国内平台
在网易云和QQ音乐上搜索Metallica

# 演出信息
查找Metallica在北京的演出信息

# 综合搜索
帮我全面了解Beyond乐队，包括他们在国内平台的信息
```

## 🛠️ 故障排除

### 常见问题

**Q: 网易云音乐搜索失败**
A: 确保NeteaseCloudMusicApi在localhost:3000运行

**Q: 某些歌词搜索失败**
A: 这是正常的，系统会尝试多个数据源并返回最佳结果

**Q: 演出信息显示"开发中"**
A: 演出信息抓取需要处理反爬虫，目前提供搜索链接

### 调试模式
```bash
LOG_LEVEL=DEBUG python start_mcp.py
```

## 🔧 自定义配置

### 环境变量
```bash
# 复制配置文件
cp .env.example .env

# 编辑配置
vim .env
```

### 主要配置项
- `NETEASE_API_BASE`: 网易云API地址
- `LOG_LEVEL`: 日志级别
- `HTTP_PROXY`: 代理设置（可选）

## 📚 更多文档

- [详细部署指南](DEPLOYMENT.md)
- [使用示例](examples.md)
- [API文档](metal_mcp/)

## 🤝 贡献

欢迎提交Issue和Pull Request来改进这个项目！

特别需要帮助的领域：
- 更多数据源集成
- 反爬虫机制优化
- 歌词匹配算法改进
- 演出信息实时更新