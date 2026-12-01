from typing import TypedDict

with open("input.txt") as file:
    input = [int(line) for line in file.read().splitlines()]


class NumCalc(TypedDict):
    num: int
    freq: int


counts: dict[int, int] = {}
for num in input:
    if num in counts:
        counts[num] = counts[num] + 1
    else:
        counts[num] = 1

id_calc: list[NumCalc] = [NumCalc(num=num, freq=freq) for num, freq in counts.items()]
# id_calc.sort(key=lambda n: n["freq"], reverse=True)
id_calc.sort(key=lambda n: n["freq"])
top_three = id_calc[0:3]
print(top_three)
product = 1
for t in top_three:
    product *= t.get("num")
print(product)
