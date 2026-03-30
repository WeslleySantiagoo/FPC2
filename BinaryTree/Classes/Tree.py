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
        if currentNode is None:
            return None
        if value == currentNode.value:
            return currentNode
        elif value > currentNode.value:
            return self._search(value, currentNode.getRight())
        else:
            return self._search(value, currentNode.getLeft())

    def minimum(self, currentNode=None):
        if self.tree == None:
            return None

        if currentNode is None:
            currentNode = self.tree

        if currentNode.getLeft() is None:
            return currentNode

        return self.minimum(currentNode.getLeft())

    def maximum(self, currentNode=None):
        if self.tree == None:
            return None

        if currentNode is None:
            currentNode = self.tree
        
        if currentNode.getRight() is None:
            return currentNode
        
        return self.maximum(currentNode.getRight())

    def sucessor(self, value):
        x = self.search(value)

        if x.getRight() != None:
            return self.minimum(x.getRight())
        
        father = x.getFather()

        while father != None and x == father.getRight():
            x = father
            father = father.getFather()
        return father

    def predecessor(self, value):
        x = self.search(value)

        if x.getLeft() != None:
            return self.maximum(x.getLeft())
        
        father = x.getFather()

        while father != None and x == father.getLeft():
            x = father
            father = father.getFather()
        return father

    def remove(self, value):
        node = self.search(value)
        if node is None:
            print("Value not found in the tree.")
            return False

        if node.count > 1:
            node.count -= 1
            return True

        parent = node.getFather()
        left = node.getLeft()
        right = node.getRight()

        # Caso 1: nó sem filhos (folha)
        if node.isLeaf():
            if parent is None:
                self.tree = None
            elif parent.getLeft() == node:
                parent.left = None
            else:
                parent.right = None
            return True

        # Caso 2: nó com apenas 1 filho
        if left is None or right is None:
            child = right if left is None else left

            if parent is None:
                self.tree = child
                child.father = None
            elif parent.getLeft() == node:
                parent.left = child
                child.father = parent
            else:
                parent.right = child
                child.father = parent
            return True

        # Caso 3: nó com 2 filhos
        successor = self.sucessor(node.value)
        successor_parent = successor.getFather()
        successor_right = successor.getRight()

        if successor_parent != node:
            if successor_parent.getLeft() == successor:
                successor_parent.left = successor_right
            else:
                successor_parent.right = successor_right

            if successor_right is not None:
                successor_right.father = successor_parent

            successor.right = right
            successor.right.father = successor

        if parent is None:
            self.tree = successor
            successor.father = None
        elif parent.getLeft() == node:
            parent.left = successor
            successor.father = parent
        else:
            parent.right = successor
            successor.father = parent

        successor.left = left
        successor.left.father = successor

        return True



        
