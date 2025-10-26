class Node:
    def __init__(self):
        self.edge = {}
        self.leaf = False
    
class Trie:
    def __init__(self):
        self.root = Node()

    def insert(self, chars): # O(n^2)
        cur_node = self.root
        for i in range(len(chars)):
            if chars[i] not in cur_node.edge:
                cur_node.edge[chars[i]] = Node()
                cur_node = cur_node.edge[chars[i]]
            if i == len(chars) - 1:
                cur_node.leaf = True

    def is_prefix_exist(self, prefix): #O(l) l: prefix length
        cur_node = self.root
        for i in range(len(prefix)):
            if prefix[i] not in cur_node.edge:
                return False
            cur_node = cur_node.edge[prefix[i]]
        if cur_node.leaf:
            print("Word")
        return True
    
trie = Trie()
words = ['hello', 'mohamed', 'rami', 'egypt', 'now']
for word in words:
    trie.insert(word)

print(trie.root.edge)
print(trie.is_prefix_exist('mohamed'))