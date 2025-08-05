def load_input() -> list[list[int]]:
  reports = []
  with open("input.txt", "r") as file:
    for line in file.readlines():
      reports.append([int(x) for x in line.split()])
  return reports

def is_safe(report: list[int]) -> bool:
  assert len(report) >= 1
  previous = report[0]
  current = report[1]
  sign = 1 if current > previous else -1
  diff = (current - previous) * sign
  if not (1 <= diff and diff <= 3):
    return False
  previous = current
  for current in report[2:]:
    diff = (current - previous) * sign
    if not (1 <= diff and diff <= 3):
      return False
    previous = current
  return True

def main():
  total_safe = 0
  for x in load_input():
    if is_safe(x):
      total_safe += 1
  print( total_safe )

if __name__ == "__main__":
  main()