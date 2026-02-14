from downloader import Downloader


def main():
    print("Hello from mrds!")
    url = "https://hls.ojhhfa.cn/videos5/ee91ebf0278d12a0b83030c18fb7ecbd/ee91ebf0278d12a0b83030c18fb7ecbd.m3u8?auth_key=1771075007-699075bfed9fb-0-dc0a5d84a875bdefcf15e4373ef6e2a3&v=3&time=0"
    name="test"
    downloader = Downloader(url,name)
    downloader.download()

if __name__ == "__main__":
    main()
