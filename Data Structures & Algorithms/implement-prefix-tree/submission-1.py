class Node:
    def __init__(self):
        self.children = [None] * 26
        self.end = False

class PrefixTree:

    def __init__(self):
        self.root = Node()

    def insert(self, word: str) -> None:
        node = self.root
        for c in word:
            i = ord(c) - ord('a')
            if node.children[i] == None:
                node.children[i] = Node()
            node = node.children[i]
        node.end = True

    def search(self, word: str) -> bool:
        node = self.root
        for c in word:
            i = ord(c) - ord('a')
            if node.children[i] == None:
                return False
            node = node.children[i]
        return node.end
        
    def startsWith(self, prefix: str) -> bool:
        node = self.root
        for c in prefix:
            i = ord(c) - ord('a')
            if node.children[i] == None:
                return False
            node = node.children[i]
        return True
        