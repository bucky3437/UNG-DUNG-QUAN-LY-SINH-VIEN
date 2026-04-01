class BTreeNode:
    def __init__(self, t, leaf=False):
        self.t = t  # Minimum degree (bậc)
        self.leaf = leaf
        self.keys = []
        self.children = []
        self.values = []  # Lưu thông tin sinh viên

class BTree:
    def __init__(self, t=3):
        self.root = BTreeNode(t, True)
        self.t = t

    def search(self, k, node=None):
        if node is None:
            node = self.root
        i = 0
        while i < len(node.keys) and k > node.keys[i]:
            i += 1
        if i < len(node.keys) and k == node.keys[i]:
            return node.values[i]
        if node.leaf:
            return None
        return self.search(k, node.children[i])

    def insert(self, k, value):
        root = self.root
        if len(root.keys) == 2 * self.t - 1:
            s = BTreeNode(self.t)
            s.children.insert(0, root)
            s.leaf = False
            self.split_child(s, 0)
            self.insert_non_full(s, k, value)
            self.root = s
        else:
            self.insert_non_full(root, k, value)

    def insert_non_full(self, node, k, value):
        i = len(node.keys) - 1
        if node.leaf:
            node.keys.append(None)
            node.values.append(None)
            while i >= 0 and k < node.keys[i]:
                node.keys[i + 1] = node.keys[i]
                node.values[i + 1] = node.values[i]
                i -= 1
            node.keys[i + 1] = k
            node.values[i + 1] = value
        else:
            while i >= 0 and k < node.keys[i]:
                i -= 1
            i += 1
            if len(node.children[i].keys) == 2 * self.t - 1:
                self.split_child(node, i)
                if k > node.keys[i]:
                    i += 1
            self.insert_non_full(node.children[i], k, value)

    def split_child(self, parent, i):
        t = self.t
        y = parent.children[i]
        z = BTreeNode(t, y.leaf)
        parent.children.insert(i + 1, z)
        parent.keys.insert(i, y.keys[t - 1])
        parent.values.insert(i, y.values[t - 1])
        z.keys = y.keys[t:]
        z.values = y.values[t:]
        y.keys = y.keys[:t - 1]
        y.values = y.values[:t - 1]
        if not y.leaf:
            z.children = y.children[t:]
            y.children = y.children[:t]

    def traverse(self, node=None, result=None):
        if result is None:
            result = []
        if node is None:
            node = self.root
        for i in range(len(node.keys)):
            if not node.leaf:
                self.traverse(node.children[i], result)
            result.append((node.keys[i], node.values[i]))
        if not node.leaf:
            self.traverse(node.children[-1], result)
        return result

    def delete(self, k):
        # Để đơn giản, không cài đặt xóa hoàn chỉnh (có thể bổ sung sau)
        pass
