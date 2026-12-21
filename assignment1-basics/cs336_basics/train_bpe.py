from collections import defaultdict
import pprint

def train_bpe(
  input_path: str, 
  vocab_size: int, 
  special_tokens: list[str]
) -> tuple[dict[int, bytes],
           list[tuple[bytes, bytes]]
]:
  
  vocab = {}
  for x in range(256):
    vocab[bytes([x])] = len(vocab)
  
  for spec in special_tokens:
    vocab[spec.encode("utf-8")] = len(vocab)
    
  counter = defaultdict(int)
  
  with open(input_path, "rb") as f:
    print('wtf')
    data = f.read()
    for b in data:
      if bytes([b]) in vocab:
        counter[bytes([b])] += 1
        
  pprint.pprint(vocab)
  
  
train_bpe('data/TinyStoriesV2-GPT4-valid.txt', 300, [" "])