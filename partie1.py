def read_one_line(filename):
  with open(filename, 'r') as f:
    filename = f.read()
  print(filename)

read_one_line("test.txt")
