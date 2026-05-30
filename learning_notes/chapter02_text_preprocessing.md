# 2章 テキストの前処理を学ぼう

自然言語処理におけるテキスト前処理の基礎を、コード実行結果と一緒に整理したノート。

## 2.1 本章の目標

- テキストの前処理とはどのような技術なのかを理解する
- テキストの前処理での用途のイメージをつかむ
- テキストの前処理で使用するライブラリや手法の使い方を理解する

## 2.2 テキストの前処理とは

機械でテキストを処理しやすくするための準備作業。日本語は平仮名・カタカナ・漢字が混在するため、適切な前処理がモデル精度に大きく影響する。

主な処理4種類:

| 種類 | 内容 |
|---|---|
| テキストのクリーニング | 改行コード/URL/絵文字/HTMLタグなど不要文字の削除 |
| 単語分割 | 形態素解析で品詞単位に分割（4章で詳細） |
| 単語の正規化 | 全半角・大小文字の統一、数値→0置換 など |
| ストップワードの除去 | 助詞・助動詞などの機能語を削除 |

## 2.3 正規表現とは

文字列の集合（パターン）を表す汎用的な記法。

| 例 | 意味 | マッチする例 |
|---|---|---|
| `[abcd]` | abcdの内の1文字 | a,b,c,d |
| `[A-Za-z0-9]` | 英数字1文字 | A |
| `^` | 行頭 | `^apple` → appleで始まる |
| `$` | 末尾 | `ing$` → ingで終わる |
| `.` | 任意の1文字 | A,B,何でも |
| `*` | 直前文字0個以上 | `.*` → 0文字以上 |
| `+` | 直前文字1個以上 | `.+` → 1文字以上 |
| `{n}` | 直前文字がn個 | `A{3}` → AAA |
| `{n,m}` | 直前文字n〜m個 | `A{1,2}` → A or AA |

郵便番号の例: `^[0-9]{3}-[0-9]{4}$`

## 2.4 reモジュールの使い方

### match / start / end / span / group

```python
import re

email = 'abc@xxx.com'
match_string = re.match(r'[a-z]+@[a-z]+\.[a-z]+', email)
print(match_string)          # <re.Match object; span=(0, 11), match='abc@xxx.com'>
print(match_string.start())  # 0
print(match_string.end())    # 11
print(match_string.span())   # (0, 11)
print(match_string.group())  # abc@xxx.com
```

### findall

```python
emails = 'abc@xxx.com def@yyy.com'
match_list = re.findall(r'[a-z]+@[a-z]+\.[a-z]+', emails)
print(match_list)  # ['abc@xxx.com', 'def@yyy.com']
```

### sub（置換）

```python
email = 'abc@xxx.com'
replace_string = re.sub(r'[a-z]+@', 'ABC@', email)
print(replace_string)  # ABC@xxx.com
```

### テキストクリーニング

```python
text = '【重要です!】明日、必ず連絡を下さい'
result = re.sub(r'[【】!]', ' ', text)
print(result)  #  重要です  明日、必ず連絡を下さい
```

## 2.5 スクレイピングとコーパス

- **スクレイピング** — Webサイトから情報を自動抽出する技術。コーパス作成によく使われる。
- **コーパス** — テキスト化された言葉を大量に集めたデータベース。自然言語処理の解析時に利用。

## 2.6 Beautiful Soup4 の使い方

### インストール

```
pip install bs4
```

### 青空文庫から「羅生門」を取得

```python
from bs4 import BeautifulSoup
from urllib import request

url = 'https://www.aozora.gr.jp/cards/000879/files/128_15261.html'
response = request.urlopen(url)
soup = BeautifulSoup(response, 'html.parser')
response.close()
```

### get_text() でHTMLタグを除去

```python
main_text = soup.find('div', class_='main_text').get_text()
```

### 改行・全角空白の除去

```python
import re
main_text = re.sub(r"[　 \n \r]", "", main_text)
```

実行結果: 27,330文字のHTML → 本文5,775文字 → クリーニング後5,669文字。

## 2.7 ストップワードとは

自然言語処理で重要度が低く処理対象外とする単語のこと（助詞、助動詞など）。出現頻度が高い割に意味解析に役立たないため除去する。

除去手順:
1. 対象文章を形態素解析で品詞ごとに分割
2. 各単語がストップワードか確認し、該当しない単語のみ保存

除去方法:

| 手法 | 内容 |
|---|---|
| 辞書ベース | 事前定義リストに基づく除去 |
| 品詞ベース | 助詞・助動詞などを一括除去 |
| 出現頻度 | 頻度に基準を設けて除去 |

## 2.8 ストップワード除去の実装

```python
stopwords_list = [w for w in stopwords_text.split("\n") if w]  # 310語

split_text_list = ['私','は','今日','、','スーパー','で','沢山','の','お','菓子','を','買っ','た','。']
result_text_list = []
for split_text in split_text_list:
    if split_text not in stopwords_list:
        result_text_list.append(split_text)

print(result_text_list)
# ['は','今日','、','スーパー','で','沢山','の','お','菓子','を','買っ','た','。']
```

「私」のみが辞書にヒットし除去される（14語→13語）。
