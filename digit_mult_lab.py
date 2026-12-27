#!/usr/bin/env python3
# -*- coding: utf-8 -*-
CYCLE = "12248326"
ROTATIONS = {CYCLE[i:] + CYCLE[:i] for i in range(len(CYCLE))}


def generate_sequence(seed: str, target_len: int = 200) -> str:
    s = seed
    while len(s) < target_len:
        s += str(int(s[-2]) * int(s[-1]))
    return s


def classify_seed(seed: str) -> dict:
    s = generate_sequence(seed, target_len=200)
    if s.endswith("00000"):
        return {"seed": seed, "type": "zero", "enter_pos": None,
                "enter_pair": "00", "pos_12248": None, "prefix": None}
    if s.endswith("11111"):
        return {"seed": seed, "type": "one", "enter_pos": 1,
                "enter_pair": "11", "pos_12248": None, "prefix": ""}

    enter_pos, enter_pair = None, None
    for i in range(len(s) - 16):
        sub = s[i:i + 8]
        if sub in ROTATIONS and s[i:] == (sub * 30)[:len(s) - i]:
            enter_pos = i + 1  # 1-based 位号
            enter_pair = s[i:i + 2]
            break

    return {
        "seed": seed,
        "type": "main",
        "enter_pos": enter_pos,
        "enter_pair": enter_pair,
        "pos_12248": s.find("12248") + 1,
        "prefix": s[:enter_pos - 1] if enter_pos > 1 else "",
    }


def main():
    results = [classify_seed(str(n)) for n in range(10, 100)]
    main_list = [r for r in results if r["type"] == "main"]
    zero_list = [r for r in results if r["type"] == "zero"]
    one_list = [r for r in results if r["type"] == "one"]

    assert len(results) == 90
    assert len(main_list) == 59
    assert len(zero_list) == 30
    assert len(one_list) == 1 and one_list[0]["seed"] == "11"
    print("✓ 全部 90 个种子断言核验通过！(主循环 59 / 零吸收 30 / 不动点 1)")


if __name__ == "__main__":
    main()
