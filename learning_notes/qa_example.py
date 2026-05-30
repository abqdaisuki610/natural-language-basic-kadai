"""
=============================================================
Extractive Question Answering（抽出型質疑応答）
=============================================================
distilbert-base-cased-distilled-squad を使用して、
テキストから質問の回答を抽出する。

※ transformers v5 では pipeline("question-answering") が削除されたため、
   AutoModelForQuestionAnswering を直接使用する。

必要ライブラリ:
    pip install transformers torch
"""

from transformers import AutoTokenizer, AutoModelForQuestionAnswering
import torch

model_name = "distilbert-base-cased-distilled-squad"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForQuestionAnswering.from_pretrained(model_name)

context = (
    "Extractive Question Answering is the task of extracting an answer from a text given a question. "
    "An example of a question answering dataset is the SQuAD dataset, which is entirely based on that task. "
    "If you would like to fine-tune a model on a SQuAD task, you may leverage the run_squad.py."
)
question = "What is extractive question answering?"

inputs = tokenizer(question, context, return_tensors="pt")
with torch.no_grad():
    outputs = model(**inputs)

start = torch.argmax(outputs.start_logits)
end = torch.argmax(outputs.end_logits) + 1
answer = tokenizer.convert_tokens_to_string(
    tokenizer.convert_ids_to_tokens(inputs["input_ids"][0][start:end])
)

print(f"Question : {question}")
print(f"Answer   : {answer}")
print(f"Position : start={start.item()}, end={end.item()}")
