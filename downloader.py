import requests
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
import re
import time
import random
from tqdm import tqdm
class Downloader:
    def __init__(self, url, name="mrds_test"):
        self.url = url
        self.name = name
        self.headers={
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        self.IV=""
        self.key_url=""
    def get_key(self):
        # 获取key文件
        key_response = requests.get(self.key_url, headers=self.headers)
        self.key = key_response.content
    def download(self):
        print(f"正在下载{self.name}...")
        # 获取m3u8文件
        response = requests.get(self.url, headers=self.headers)
        # 解析m3u8文件，获取ts文件列表和key信息
        m3u8_content = response.text
        # 提取key的URL和IV
        key_url_match = re.search(r'URI="([^"]+)"', m3u8_content)
        iv_match = re.search(r'IV=0x(.*?)\n', m3u8_content)
        # IV去掉前面的0x

        # 下载ts文件并解密
        # ts文件名后缀加上_encrypted，解密后的文件名去掉_encrypted
        self.IV_hex=iv = iv_match.group(1)
        self.key_url=key_url_match.group(1)
        self.get_key()
        
        ts_pattern=re.compile(r'^(https?://[^\s]+\.ts.*?\n)', re.MULTILINE)
        ts_list=ts_pattern.findall(m3u8_content)
        with open(f'{self.name}.mp4', "wb") as f:
            for ts_url in tqdm(ts_list):
                ts_response = requests.get(ts_url, headers=self.headers)
                encrypted_ts_data = ts_response.content
                while len(encrypted_ts_data) == 0:
                    time.sleep(0.5 * random.random())
                    ts_response = requests.get(ts_url, headers=self.headers)
                    encrypted_ts_data = ts_response.content
                # 将 IV 从十六进制转为 bytes
                cipher = AES.new(self.key, AES.MODE_CBC, bytes.fromhex(self.IV_hex))
                decrypted_ts_data = unpad(cipher.decrypt(encrypted_ts_data), AES.block_size)
                f.write(decrypted_ts_data)