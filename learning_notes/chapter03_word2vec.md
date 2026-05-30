# 3章 Word2Vecで単語間の類似度を測定してみよう

単語の分散表現とWord2Vecの基礎を、コード実行結果と一緒に整理したノート。

## 3.1 本章の目標

- 分散表現とはどのような技術なのかを理解する
- 分散表現での用途のイメージをつかむ
- 単語の分散表現で使用するライブラリや手法の使い方を理解する

## 3.2 分散表現とは

単語を数値（ベクトル）で表現する手法のひとつ。1単語を**数百次元程度のベクトル**で表す。

### one-hotエンコーディング（従来手法）

- 単語数と同じ次元数のベクトルで、該当単語のみ1、他は0
- 例: 「犬,猫,猿,鳥,馬」のうち「猫」→ `[0,1,0,0,0]`

**欠点:**
1. 単語が増えると次元数が増える → モデル再学習が必要
2. ベクトル間の内積が0になり、類似度計算ができない

### 分散表現

- 50〜300次元の実数値ベクトル
- 次元数が固定
- ベクトル間の演算で意味的な類似度を測れる

## 3.3 Word2Vecとは

単語の分散表現を学習するための手法。**「単語の意味はその近傍の単語によって決まる」** という分布仮説に基づく。

### 特徴

- 2層のニューラルネットワークで構成（シンプル＆高速）
- `King - Man + Woman ≒ Queen` のような意味演算が可能

### 内部モデル

| モデル | 入力 → 出力 |
|---|---|
| **Skip-gram** | 中心単語 → 周辺単語 |
| **CBOW** | 周辺単語 → 中心単語 |

### 発展系

- **fastText** — Word2Vecより高速。10億語を10分以内で学習可能
- **Doc2Vec** — 文章間の類似度・ベクトル計算

## 3.4 gensimの使い方

### インストール

```
pip install gensim
```

## 3.5 Word2Vecを使ってみよう

### コーパス読み込み（text8）

```python
import gensim.downloader as api

corpus = api.load("text8")
api.info("text8")
```

text8の情報:
- description: First 100,000,000 bytes of plain text from Wikipedia
- file_size: 33,182,058 bytes
- num_records: 1701

### モデル学習（デフォルト = CBOW）

```python
from gensim.models import Word2Vec

model = Word2Vec(corpus)
print(model)
# Word2Vec<vocab=71290, vector_size=100, alpha=0.025>
```

| パラメータ | 値 |
|---|---|
| 単語数 (vocab) | 71,290 |
| ベクトル次元数 (vector_size) | 100 |
| 学習係数 (alpha) | 0.025 |

## 3.6 cos類似度とは

2つの単語/文章を比較するベクトル空間モデルの計算手法。

- 値の範囲: 0〜1
- 1に近いほど類似度が高い

## 3.7 単語間の類似度を測定

### CBOWでの `japan` 類似度TOP10

```python
similarity_words = model.wv.most_similar("japan")
```

| 順位 | 単語 | 類似度 |
|---|---|---|
| 1 | china | 0.7996 |
| 2 | taiwan | 0.6533 |
| 3 | brazil | 0.5890 |
| 4 | indonesia | 0.5880 |
| 5 | turkey | 0.5874 |
| 6 | japanese | 0.5758 |
| 7 | singapore | 0.5754 |
| 8 | europe | 0.5731 |
| 9 | australia | 0.5726 |
| 10 | russia | 0.5693 |

### Skip-gram (sg=1) での `japan` 類似度TOP10

```python
model_sg = Word2Vec(corpus, sg=1)
model_sg.wv.most_similar("japan")
```

| 順位 | 単語 | 類似度 |
|---|---|---|
| 1 | china | 0.8188 |
| 2 | korea | 0.7705 |
| 3 | taiwan | 0.7407 |
| 4 | singapore | 0.7189 |
| 5 | india | 0.7034 |
| 6 | thailand | 0.6840 |
| 7 | japanese | 0.6824 |
| 8 | osaka | 0.6701 |
| 9 | kong | 0.6644 |
| 10 | hong | 0.6632 |

→ Skip-gram の方がアジア諸国や日本の都市（osaka, hong kong）など、より意味的に近い単語を上位に学習している。

### `tea` での類似度（CBOW）

| 順位 | 単語 | 類似度 |
|---|---|---|
| 1 | coffee | 0.8285 |
| 2 | meat | 0.7750 |
| 3 | vegetables | 0.7663 |
| 4 | beer | 0.7646 |
| 5 | beef | 0.7594 |

→ 飲料・食品の意味カテゴリを学習できているのが分かる。

### 学習済み単語の確認

```python
model.wv.index_to_key   # gensim 4.x
# model.wv.index2entity # gensim 3.x
```

text8では先頭30語が `['the','of','and','one','in','a','to','zero','nine','two',...]` と頻出機能語＋数値が並ぶ。

## 学んだポイント

1. **分散表現** は意味の似た単語をベクトル空間で近くに配置する
2. **Word2Vec** はSkip-gram/CBOWの2つのアルゴリズムを内部に持つ
3. **cos類似度** で単語間の意味的距離を定量化できる
4. **Skip-gram は精度が高く**、CBOWは学習が速いというトレードオフ
5. text8はWikipediaから抽出された前処理済みコーパスで、学習用に便利
