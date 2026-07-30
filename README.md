# amzn-url-shortener

Amazonの商品URLからASIN(商品ID)を抽出し、短縮URLを生成するツールです。CLIとしても、Pythonライブラリとしても利用できます。

```
https://www.amazon.co.jp/product-name/dp/B0ABCDEFGH/ref=sr_1_1
→ https://www.amazon.co.jp/dp/B0ABCDEFGH/
```

## インストール

```bash
uv add git+https://github.com/motegi485/amzn_url_shortener.git
# または
pip install git+https://github.com/motegi485/amzn_url_shortener.git
```

## 使い方

### ライブラリとして

```python
from amzn_url_shortener import shorten_amazon_url

shorten_amazon_url("https://www.amazon.co.jp/dp/B0ABCDEFGH/ref=xyz")
# => 'https://www.amazon.co.jp/dp/B0ABCDEFGH/'

shorten_amazon_url("https://example.com/no-asin-here")
# => None (ASINが見つからない場合)
```

`amzn_url`引数でベースURLを差し替え可能です(デフォルトは`https://www.amazon.co.jp/`)。

### CLIとして

```bash
uv run amzn-url-shortener
# または、リポジトリ内で
uv run main.py
```

URLの入力を求められるので、Amazonの商品URLを貼り付けてください。

## 制限事項

- ASIN(英大文字・数字10文字)を`dp/`の直後から抽出します。`/gp/product/<ASIN>/`形式のURLには対応していません。
- ライブラリとして利用する場合、入力値の検証は行いません(空文字列やASINを含まない文字列を渡すと`None`が返ります)。

## License

MIT
