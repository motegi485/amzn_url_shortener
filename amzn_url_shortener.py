import re

AMZN_BASE_URL = "https://www.amazon.co.jp/"


def shorten_amazon_url(product_url: str, amzn_url: str = AMZN_BASE_URL) -> str | None:
    """商品URLからASIN部分(dp/XXXXXXXXXX/)を抽出し、短縮URLを生成する。
    ASINが見つからない場合はNoneを返す。
    """
    match = re.search(r"dp/([A-Za-z0-9]{10})(?![A-Za-z0-9])", product_url)
    if match is None:
        return None
    asin = match.group(1).upper()
    base_url = amzn_url if amzn_url.endswith("/") else f"{amzn_url}/"
    return f"{base_url}dp/{asin}/"


def cli() -> None:
    product_url = input("短縮したい商品のURLを入力: ")
    shortened_url = shorten_amazon_url(product_url)

    print("")
    if shortened_url is None:
        print("商品ID（ASIN）が見つかりませんでした")
    else:
        print("=== 短縮後の商品URL ===")
        print(shortened_url)
