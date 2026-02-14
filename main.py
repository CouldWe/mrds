from downloader import Downloader
from videoinfo import VideoInfo


def main():
    # 获取视频信息
    url=input('请输入视频URL: ')
    video_info = VideoInfo(url)
    title,source_url=video_info.get_video_info()
    print(f"视频标题: {title}")
    print(f"视频源URL: {source_url}")
    # 下载
    downloader = Downloader(source_url,title)
    downloader.download()

if __name__ == "__main__":
    main()
