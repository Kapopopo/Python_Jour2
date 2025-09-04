def copy_characters(input_file, output_file, nb: int):
    with open(input_file, 'r') as s:
        content = s.read(nb)

    with open(output_file, 'a') as d:
        d.write(content + '\n')

copy_characters("test.txt", "chien.txt", 7)
