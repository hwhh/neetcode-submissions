class PrefixTree:

    def __init__(self):
        self.root = {}

    def insert(self, word: str) -> None:
        node = self.root
        for c in word:
            if c not in node: 
                node[c] = {}
            node = node[c]
        node['-'] = True

    
    def seek_to_position(self, word):
        node = self.root
        for c in word: 
            if c not in node: 
                return None
            node = node[c]
        return node
                
                                
    def search(self, word: str) -> bool:
        node = self.seek_to_position(word)
        return node is not None and '-' in node 
        

    def startsWith(self, prefix: str) -> bool:
        node = self.seek_to_position(prefix)
        return node is not None
        
        