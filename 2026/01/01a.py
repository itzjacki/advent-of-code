with open("01/input.txt", "r") as f:
  splitfile = f.read().split("\n")

  frequency_table = {}
  for line in splitfile:
    if line in frequency_table:
      frequency_table[line] += 1
    elif not line == "":
      frequency_table[line] = 1

  ordered_list = [(int(value), int(key))
                  for key, value in frequency_table.items()]
  ordered_list.sort(reverse=True)
  print(ordered_list[0][1] * ordered_list[1][1] * ordered_list[2][1])
