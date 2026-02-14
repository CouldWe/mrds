import requests,re
class VideoInfo:
    def __init__(self, url):
        self.url = url
        self.headers={
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
    def get_video_info(self):
        # 获取页面源代码
        response = requests.get(self.url, headers=self.headers)
        html = response.text
        title_pattern=r'<meta property="og:title".*?content="(.*?)".*?>'
        title_match=re.search(title_pattern,html)
        source_url_pattern=r'"url":"(https:\\/\\/hls\.ojhhfa\.cn\\/videos5\\/.*?\.m3u8\?auth_key=.*?)"'
        source_url_match=re.search(source_url_pattern,html)
        source_url=source_url_match.group(1).replace("\\/","/")
        return title_match.group(1),source_url