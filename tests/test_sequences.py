from digit_mult_lab import classify_seed


def test_attractor_partition():
    res = [classify_seed(str(n)) for n in range(10, 100)]
    assert sum(r["type"] == "main" for r in res) == 59
    assert sum(r["type"] == "zero" for r in res) == 30
    assert sum(r["type"] == "one" for r in res) == 1


def test_edge_cases():
    # 直接入环但 12248 出现较晚
    r22 = classify_seed("22")
    assert r22["enter_pos"] == 1 and r22["pos_12248"] == 8
    # 最长过渡前缀
    r31 = classify_seed("31")
    assert r31["enter_pos"] == 21 and r31["pos_12248"] == 27
    # 无 0 无 5 却归零
    for s in ("69", "78", "87", "96"):
        assert classify_seed(s)["type"] == "zero"
