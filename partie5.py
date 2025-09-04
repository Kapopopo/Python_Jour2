def write_text_better(filename, text):
  with open(filename, "w") as f:
    f.write(text)
    f.close()

write_text_better("ioio.txt", "miaopu")


def copy_characters_better(input_file, output_file, nb:int):
    with open(input_file, 'r') as s:
        input_file = s.read(nb)

    with open(output_file, 'a') as d:
        d.write(output_file)

copy_characters_better("test.txt", "chien.txt", 7)