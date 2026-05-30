"""
=============================================================
6.7 BERTで感情分析をしてみよう
=============================================================
日本語 fine-tuned BERT (koheiduck/bert-japanese-finetuned-sentiment)
を使用して、テキストの感情（POSITIVE / NEGATIVE）を判定する。

必要ライブラリ:
    pip install transformers torch fugashi ipadic unidic-lite

実行結果の例:
    sentence1: 嬉しい, label: POSITIVE, with score: 0.9909
    sentence2: 悲しい, label: NEGATIVE, with score: 0.9941
"""

from transformers import pipeline

classifier = pipeline(
    task="sentiment-analysis",
    model="koheiduck/bert-japanese-finetuned-sentiment",
    tokenizer="koheiduck/bert-japanese-finetuned-sentiment"
)

sentence1 = "嬉しい"
sentence2 = "悲しい"
result1 = classifier(sentence1)[0]
result2 = classifier(sentence2)[0]

print(f"sentence1: {sentence1}, label: {result1['label']}, with score: {round(result1['score'], 4)}")
print(f"sentence2: {sentence2}, label: {result2['label']}, with score: {round(result2['score'], 4)}")
