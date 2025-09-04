def read_all_lines(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()
    list2 = lines[::2]

    return print(lines, list2)

read_all_lines("test.txt")