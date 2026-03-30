from Classes.Tree import Tree
from Classes.Node import Node


def test():
    arvore = Tree()
    lista = [7, 4, 6, 3, 11, 9, 2, 18, 14, 19, 12, 17, 22, 20, 21, 10, 13, 15, 16, 8, 5]
    for e in lista:
        arvore.insert(e)

    # Node.printNode(arvore.search(2))
    # print(arvore.minimum())
    # print(arvore.maximum())
    # print(arvore.search(2))
    # Node.printNode(arvore.sucessor(13))
    Node.printNode(arvore.predecessor(12))


def main():
    arvore = Tree()
    response = None
    while response != 4:
        print("-"*30)
        print("Select an option:\n1 - Insert a value\n2 - Search for a value\n3 - Remove a value\n4 - Exit")
        print("-"*30)
        response = int(input("Option: "))
        print("-"*30)

        match response:
            case 1:
                value = int(input("Value to insert: "))
                arvore.insert(value)
            case 2:
                value = int(input("Value to search: "))
                arvore.search(value)
            case 3:
                value = int(input("Value to remove: "))
                arvore.remove(value)
            case 4:
                print("Exiting...")
            case _:
                print("Invalid option. Please try again.")


if __name__ == "__main__":
    # main()
    test()
