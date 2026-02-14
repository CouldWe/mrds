import requests
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
import os
class Downloader:
    def __init__(self, url, name="mrds_test"):
        self.url = url
        self.name = name
        self.headers={
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        self.IV=""
        self.key_file="crypt.key"
    def download(self):
        print(f"正在下载{self.name}...")
        # 获取m3u8文件
        # response = requests.get(self.url, headers=self.headers)
        # 解析m3u8文件，获取ts文件列表和key信息
        # 下载ts文件并解密
        # ts文件名后缀加上_encrypted，解密后的文件名去掉_encrypted

        self.IV_hex=iv = "c8dc33357960b6a9f47c5bb87e2e09af"
        # IV去掉前面的0x

        with open(self.key_file, "rb") as f:
            self.key = f.read()
        
        ts_list=["https://mts.delipu.cc/videos5/ee91ebf0278d12a0b83030c18fb7ecbd/ee91ebf0278d12a0b83030c18fb7ecbd0.ts?auth_key=1771076488-41-0-dca4539f608ddda1200068c2d04ae5a1","https://mts.delipu.cc/videos5/ee91ebf0278d12a0b83030c18fb7ecbd/ee91ebf0278d12a0b83030c18fb7ecbd1.ts?auth_key=1771076488-41-0-a11c29d5c43da96c3099898706bfb3e2"]
        for ts_url in ts_list:
            ts_response = requests.get(ts_url, headers=self.headers)
            encrypted_ts_data = ts_response.content
        # 将 IV 从十六进制转为 bytes
            cipher = AES.new(self.key, AES.MODE_CBC, bytes.fromhex(self.IV_hex))
            decrypted_ts_data = unpad(cipher.decrypt(encrypted_ts_data), AES.block_size)
            # ts_filename = os.path.basename(ts_url).split("?")[0]
            with open('test.mp4', "ab") as f:
                f.write(decrypted_ts_data)