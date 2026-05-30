"""
第7章: GPT-2モデルを使って文章生成をしよう

GPT-2とは:
    - 2019年にOpenAIが発表したTransformerベースのテキスト生成モデル
    - 与えられたテキストの単語をもとに、逐次的に次の単語を予測する
    - 「あまりにも高度な文章が作成でき、危険過ぎる」と危惧されたほどの性能

日本語モデル (rinna社):
    - japanese-gpt2-xsmall
    - japanese-gpt2-small  ← 本章で使用
    - japanese-gpt2-medium
    - japanese-gpt-1b

必要ライブラリ:
    pip install sentencepiece
    pip install transformers
"""

from transformers import T5Tokenizer, AutoModelForCausalLM

# =============================================================
# 1. モデルの読み込み
# =============================================================
tokenizer = T5Tokenizer.from_pretrained("rinna/japanese-gpt2-small")
model = AutoModelForCausalLM.from_pretrained("rinna/japanese-gpt2-small")

# =============================================================
# 2. 文章生成
#    - do_sample=True: ランダムサンプリングで多様な文章を生成
#    - max_length: 生成するトークン数の上限
#    - num_return_sequences: 生成する文章の数
# =============================================================
input_ids = tokenizer.encode("自然言語処理とは,", return_tensors="pt")

output = model.generate(
    input_ids,
    do_sample=True,
    max_length=30,
    num_return_sequences=3,
)

print("=== GPT-2 文章生成結果 ===")
for i, text in enumerate(tokenizer.batch_decode(output)):
    print(f"  [{i+1}] {text}")
