import re


# amazonの商品urlを設定
amzn_url ="https://www.amazon.co.jp/"
product_url = input("短縮したい商品のURLを入力: ")


def main(amzn_url, product_url):
    try:
        # 商品ID部分(dp/XXXXXXXXXX/)を取り出す
        product_id = re.search(r"dp/.+?/", product_url).group()
        shortened_url = amzn_url + product_id

        print("")
        print("=== 短縮後の商品URL ===")
        print(shortened_url)
    except AttributeError:
        print("")
        print("商品ID（ASIN）が見つかりませんでした")


if __name__ == "__main__":
    main(amzn_url, product_url)