#밥값 내기 룰렛

import random
import time

try:
    import readline
except ImportError:  # 윈도우 등 readline 이 없는 환경
    readline = None

SAMPLE = "김민준, 이서연, 박도윤, 최지우, 정하준, 강수아, 조은우, 윤예린, 장시우, 임채원"


def input_with_default(prompt, default):
    """입력난에 기본값을 미리 채워둔다. (그대로 엔터 / 지우고 새로 입력 가능)"""
    if readline is None:
        return input(prompt)
    readline.set_startup_hook(lambda: readline.insert_text(default))
    try:
        return input(prompt)
    finally:
        readline.set_startup_hook()


print("오늘 밥값은 누가 낼까요?")
print("이름을 쉼표(,)로 구분해서 입력하세요. (지우고 새로 입력해도 됩니다)")
print(">> 입력한 뒤 Enter 를 눌러야 추첨이 시작됩니다! <<")
print()

text = input_with_default("이름: ", SAMPLE)
if not text.strip():  # 미리 채우기가 안 되는 환경이면 빈 입력 = 샘플 사용
    text = SAMPLE

names = [name.strip() for name in text.split(",") if name.strip()]

if len(names) < 2:
    print("최소 2명 이상 입력해주세요.")
    raise SystemExit

winner = random.choice(names)

print()
print(f"{len(names)}명 중에서 뽑습니다... {', '.join(names)}")
print()

# 롤링: 처음엔 빠르게, 뒤로 갈수록 느려지다가 당첨자에서 멈춤
delay = 0.05
index = random.randrange(len(names))
rounds = len(names) * 3 + names.index(winner) - index

for step in range(rounds):
    index = (index + 1) % len(names)
    print(f"\r  >> {names[index]}        ", end="", flush=True)
    time.sleep(delay)
    if step > rounds - 10:
        delay += 0.08

print(f"\r  >> {winner}        ")
print()
print("=" * 30)
print(f"  축하합니다, {winner}님!")
print(f"  오늘 밥값은 {winner}님이 쏩니다!")
print("=" * 30)
