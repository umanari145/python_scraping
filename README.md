# python_scraping


##uvについて
```
uv は Python のパッケージ管理を「爆速」かつ「シンプル」にしてくれる、新世代のオールインワンツールです。
```

project.toml
```
このプロジェクトに必要な情報を 1 つにまとめた設計図」 

```
```
# プロジェクトの概要
[project]
name = "python-scraping"
version = "0.1.0"
description = "Python scraping environment (minimal)"
readme = "README.md"
requires-python = ">=3.13"
# 必要なライブラリのリスト
dependencies = [
    "httpx>=0.28.0",
    "beautifulsoup4>=4.13.0",
    "lxml>=5.3.0",
]
```



https://qiita.com/s_tsuchida/items/8849d3a47119d1a8c4cd