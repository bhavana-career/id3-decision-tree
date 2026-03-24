import math
import csv

def load_csv(filename):
    lines = csv.reader(open(filename, "r"))
    dataset = list(lines)
    headers = dataset.pop(0)
    return dataset, headers

class Node:
    def __init__(self, attribute):
        self.attribute = attribute
        self.children = []
        self.answer = ""

def subtables(data, col, delete):
    dic = {}
    coldata = [row[col] for row in data]
    attr = list(set(coldata))

    counts = [0] * len(attr)
    r = len(data)
    c = len(data[0])

    for x in range(len(attr)):
        for y in range(r):
            if data[y][col] == attr[x]:
                counts[x] += 1

    for x in range(len(attr)):
        dic[attr[x]] = [[0 for _ in range(c)] for _ in range(counts[x])]
        pos = 0
        for y in range(r):
            if data[y][col] == attr[x]:
                if delete:
                    row = data[y][:]
                    del row[col]
                    dic[attr[x]][pos] = row
                else:
                    dic[attr[x]][pos] = data[y]
                pos += 1

    return attr, dic

def entropy(S):
    attr = list(set(S))
    if len(attr) == 1:
        return 0

    counts = [S.count(attr[i]) / len(S) for i in range(len(attr))]
    sums = 0
    for cnt in counts:
        sums += -cnt * math.log(cnt, 2)
    return sums

def compute_gain(data, col):
    attr, dic = subtables(data, col, delete=False)
    total_size = len(data)
    total_entropy = entropy([row[-1] for row in data])

    for x in range(len(attr)):
        ratio = len(dic[attr[x]]) / total_size
        ent = entropy([row[-1] for row in dic[attr[x]]])
        total_entropy -= ratio * ent

    return total_entropy

def build_tree(data, features):
    lastcol = [row[-1] for row in data]

    if len(set(lastcol)) == 1:
        node = Node("")
        node.answer = lastcol[0]
        return node

    n = len(data[0]) - 1
    gains = [compute_gain(data, col) for col in range(n)]
    split = gains.index(max(gains))

    node = Node(features[split])
    fea = features[:split] + features[split+1:]

    attr, dic = subtables(data, split, delete=True)

    for x in range(len(attr)):
        child = build_tree(dic[attr[x]], fea)
        node.children.append((attr[x], child))

    return node

def print_tree(node, level):
    if node.answer != "":
        print("\t" * level, node.answer)
        return

    print("\t" * level, node.attribute)

    for value, n in node.children:
        print("\t" * (level+1), value)
        print_tree(n, level+2)

def classify(node, x_test, features):
    if node.answer != "":
        print(node.answer)
        return

    pos = features.index(node.attribute)

    for value, n in node.children:
        if x_test[pos] == value:
            classify(n, x_test, features)

dataset, features = load_csv("data3.csv")
node1 = build_tree(dataset, features)

print("Decision Tree:")
print_tree(node1, 0)

testdata, features = load_csv("data3_test.csv")

for xtest in testdata:
    print("Test:", xtest)
    print("Output:", end=" ")
    classify(node1, xtest, features)