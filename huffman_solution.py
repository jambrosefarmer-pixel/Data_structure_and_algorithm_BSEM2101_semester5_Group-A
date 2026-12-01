import heapq
from collections import Counter

class HuffmanNode:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):   # for heap comparisons
        return self.freq < other.freq


def build_huffman_tree(frequencies: dict):
    heap = [HuffmanNode(ch, f) for ch, f in frequencies.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = HuffmanNode(None, left.freq + right.freq)
        merged.left, merged.right = left, right
        heapq.heappush(heap, merged)
    return heap[0]


def generate_codes(node, prefix="", codes=None):
    if codes is None: codes = {}
    if node is None: return codes
    if node.char is not None:
        codes[node.char] = prefix or "0"   # single-symbol edge case
    generate_codes(node.left, prefix + "0", codes)
    generate_codes(node.right, prefix + "1", codes)
    return codes


def huffman_encoding(frequencies: dict):
    root = build_huffman_tree(frequencies)
    codes = generate_codes(root)
    total_bits = sum(freq * len(codes[ch]) for ch, freq in frequencies.items())
    return codes, total_bits


if __name__ == "__main__":
    freqs = {'a': 2, 'b': 4, 'c': 8, 'd': 16, 'e': 16}
    codes, total_bits = huffman_encoding(freqs)
    print("Huffman codes:")
    for ch in sorted(codes):
        print(f"  {ch}: {codes[ch]}")
    print(f"\nEncoded file length: {total_bits} bits")
    # Full encoded string (concatenating one copy of each symbol):
    encoded = "".join(codes[ch] for ch in sorted(freqs))
    print(f"Example encoded string: {encoded}")