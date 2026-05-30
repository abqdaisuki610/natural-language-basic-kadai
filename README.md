# natural-language-basic-kadai

侍テラコヤ「自然言語処理の基礎を学ぼう」コースの学習リポジトリ。

## 構成

```
natural-language-basic-kadai/
├── README.md                                  # 本ファイル
├── kadai_002/                                 # 課題2: テキスト前処理
│   └── kadai_002.ipynb                        # 夏目漱石『文壇の趨勢』の前処理
└── learning_notes/                            # 学習ノート
    ├── chapter02_text_preprocessing.md        # 2章 テキストの前処理
    └── chapter03_word2vec.md                  # 3章 Word2Vecで類似度測定
```

## 学習トピック

### 2章: テキストの前処理

- 正規表現 (re モジュール) — match / findall / sub
- Beautiful Soup4 によるスクレイピング
- 青空文庫「羅生門」の本文抽出
- 辞書ベースのストップワード除去

### 3章: Word2Vec

- 分散表現とone-hotエンコーディングの違い
- gensim を使った Word2Vec モデル学習
- text8 (Wikipedia由来) コーパスでの学習
- cos類似度による単語間類似度の測定
- Skip-gram と CBOW の比較

## 課題

| ディレクトリ | 内容 |
|---|---|
| `kadai_002/` | スクレイピング + HTML/改行除去 + ストップワード除去 |

## 環境

- Python 3.13
- gensim 4.4.0
- BeautifulSoup4
- 学習環境: Google Colaboratory / ローカル
