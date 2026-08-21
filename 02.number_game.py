#숫자 맞추기 게임

import random

answer = random.randint(1, 100)
count = 0

print("1부터 100 사이의 숫자를 맞춰보세요!")

while True:
    guess = input("숫자 입력: ")

    if not guess.strip().lstrip("-").isdigit():
        print("숫자만 입력해주세요.")
        continue

    guess = int(guess)

    if guess < 1 or guess > 100:
        print("1부터 100 사이의 숫자를 입력해주세요.")
        continue

    count += 1

    if guess < answer:
        print("더 큰 숫자입니다.")
    elif guess > answer:
        print("더 작은 숫자입니다.")
    else:
        print(f"정답입니다! {count}번 만에 맞추셨습니다.")
        break
