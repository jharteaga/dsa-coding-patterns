# #region scan
def prefix_counts_scan(words: list[str], prefixes: list[str]) -> list[int]:
    result = [0] * len(prefixes)
    for q, prefix in enumerate(prefixes):
        for word in words:
            if word.startswith(prefix):  # compares up to len(prefix) characters
                result[q] += 1
    return result
# #endregion

# #region trie
class TrieNode:
    def __init__(self):
        self.children: dict[str, 'TrieNode'] = {}
        self.count = 0  # how many words pass through this node

def prefix_counts(words: list[str], prefixes: list[str]) -> list[int]:
    root = TrieNode()

    # Build: one node per character, shared by all words with the same prefix.
    for word in words:
        node = root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()  # @create
            node = node.children[ch]
            node.count += 1  # @count

    # Query: walk down one character at a time.
    result = []
    for prefix in prefixes:
        node = root
        for ch in prefix:
            if ch not in node.children:  # @walk
                node = None  # @dead
                break
            node = node.children[ch]
        result.append(node.count if node else 0)  # @answer
    return result
# #endregion
