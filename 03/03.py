def parseMap(map_string):
    map_lists = [list(line) for line in map_string.splitlines()]
    tree_map = []
    for y in range(len(map_lists)):
        for x in range(len(map_lists[0])):
            if map_lists[y][x] == "#":
                tree_map.append((x, y))
    # print(tree_map)
    return tree_map


def isSquare(tree_pair, tree_map):
    left_tree = tree_pair[0]
    right_tree = tree_pair[1]
    side_length = right_tree[0] - left_tree[0]
    bottom_left = (left_tree[0], left_tree[1] + side_length)
    bottom_right = (right_tree[0], right_tree[1] + side_length)
    if bottom_left in tree_map and bottom_right in tree_map:
        # print("yup, it's a square")
        return True
    else:
        # print("nah, not a square")
        return False


def findAllSquares(tree_map):
    squareCount = 0
    for i in range(len(tree_map)):
        for j in range(i + 1, len(tree_map)):
            l_row = tree_map[i][1]
            r_row = tree_map[j][1]
            if l_row != r_row:
                break
            if isSquare((tree_map[i], tree_map[j]), tree_map):
                squareCount += 1
    print(squareCount)
    return squareCount


def findRotatedSquares(tree_map):
    tree_set = set(tree_map)
    squareCount = 0
    for i in range(len(tree_map)):
        for j in range(i + 1, len(tree_map)):
            tree_1 = tree_map[i]
            tree_2 = tree_map[j]
            side_vector = (tree_2[0] - tree_1[0], tree_2[1] - tree_1[1])
            rotated_vector = (side_vector[1], -1 * side_vector[0])
            if rotated_vector[0] <= 0 or rotated_vector[1] < 0:
                continue
            tree_3 = (tree_1[0] + rotated_vector[0], tree_1[1] + rotated_vector[1])
            tree_4 = (tree_2[0] + rotated_vector[0], tree_2[1] + rotated_vector[1])
            if tree_3 in tree_set and tree_4 in tree_set:
                squareCount += 1
    print(squareCount)
    return squareCount


example_map = parseMap("""#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
""")


def main():
    isSquare(((1, 0), (4, 0)), example_map)

    findAllSquares(example_map)
    findRotatedSquares(example_map)

    with open("input") as file:
        input_text = file.read()

    findAllSquares(parseMap(input_text))
    findRotatedSquares(parseMap(input_text))


if __name__ == "__main__":
    main()
