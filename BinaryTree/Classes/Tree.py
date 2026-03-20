from Classes.Node import Node


class Tree():
    def __init__(self):
        self.tree = None

    def _extract_value(self, value):
        if isinstance(value, Node):
            return value.value
        return value

    def insert(self, value):
        value = self._extract_value(value)
        if self.tree is None:
            self.tree = Node(value)
        else:
            self._insert(value, self.tree)

    def _insert(self, value, currentNode):
        if value < currentNode.value:
            if currentNode.getLeft() is None:
                currentNode.left = Node(value)
                currentNode.left.father = currentNode
            else:
                self._insert(value, currentNode.left)
        
        elif value > currentNode.value:
            if currentNode.getRight() is None:
                currentNode.right = Node(value)
                currentNode.right.father = currentNode
            else:
                self._insert(value, currentNode.right)

        else:
            currentNode.count += 1

    def search(self, value):
        if self.tree == None:
            return None
        else:
            return self._search(value, self.tree)

    def _search(self, value, currentNode):
        if value == currentNode.value:
            return currentNode
        elif value > currentNode.value:
            return self._search(value, currentNode.getRight())
        else:
            return self._search(value, currentNode.getLeft())

    def remove(self, value):
        pass
