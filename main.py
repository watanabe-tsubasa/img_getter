import asyncio
import aiohttp
import os
import sys
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup


async def fetch_html(session: aiohttp.ClientSession, url: str) -> str:
    async with session.get(url) as response:
        response.raise_for_status()
        return await response.text()


async def download_image(session: aiohttp.ClientSession, img_url: str, save_dir: str):
    try:
        async with session.get(img_url) as response:
            response.raise_for_status()
            content = await response.read()

            # ファイル名抽出
            parsed = urlparse(img_url)
            filename = os.path.basename(parsed.path)

            if not filename:
                print(f"スキップ（ファイル名取得不可）: {img_url}")
                return

            filepath = os.path.join(save_dir, filename)

            with open(filepath, "wb") as f:
                f.write(content)

            print(f"保存完了: {filename}")

    except Exception as e:
        print(f"ダウンロード失敗: {img_url} -> {e}")


async def main():
    if len(sys.argv) != 3:
        print("使用方法: uv run main.py <フォルダ名> <URL>")
        sys.exit(1)

    folder_name = sys.argv[1]
    target_url = sys.argv[2]

    # フォルダ作成
    os.makedirs(folder_name, exist_ok=True)

    async with aiohttp.ClientSession() as session:
        # HTML取得
        print("HTML取得中...")
        html = await fetch_html(session, target_url)

        # 画像抽出
        soup = BeautifulSoup(html, "html.parser")
        img_tags = soup.find_all("img")

        img_urls = []
        for img in img_tags:
            src = img.get("src")
            if src:
                # 相対パス対応
                full_url = urljoin(target_url, src)
                img_urls.append(full_url)

        print(f"{len(img_urls)} 件の画像を検出")

        # 非同期ダウンロード（並列実行）
        tasks = [
            download_image(session, img_url, folder_name)
            for img_url in img_urls
        ]

        await asyncio.gather(*tasks)


if __name__ == "__main__":
    asyncio.run(main())