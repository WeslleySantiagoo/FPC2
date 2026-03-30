class Node():
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.father = None
        self.count = 1

    def isRoot(self):
        return self.getFather() is None

    def isLeaf(self):
        return self.getLeft() is None and self.getRight() is None

    def isRight(self):
        father = self.getFather()
        if father == None:
            return False
        elif father.getRight() == self:
            return True
        else:
            return False

    def isLeft(self):
        father = self.getFather()
        if father == None:
            return False
        elif father.getLeft() == self:
            return True
        else:
            return False

    def getInfo(self):
        return self.value

    def getLeft(self):
        return self.left

    def getRight(self):
        return self.right

    def getValueLeft(self):
        if self.left is not None:
            return self.left.value
        return None

    def getValueRight(self):
        if self.right is not None:
            return self.right.value
        return None

    def getFather(self):
        return self.father

    def getValueFather(self):
        if self.father is not None:
            return self.father.value
        return None

    def getBrother(self):
        father = self.getFather(self)
        if self.father is None:
            return None
        elif self.isLeft() == self:
            return father.getRight()
        else:
            return father.getLeft()

    def printNode(self):
        if self is None:
            print("Node is None")
            return
        
        print(f"ValueFather: {self.getValueFather()}")
        print(f"Value: {self.value}")
        print(f"ValueLeft: {self.getValueLeft()}")
        print(f"ValueRight: {self.getValueRight()}")
        print(f"Count: {self.count}")
        print(f"isLeft: {self.isLeft()}")
        print(f"isRight: {self.isRight()}")
