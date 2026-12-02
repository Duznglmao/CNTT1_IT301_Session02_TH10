"""Nghiên cứu mở rộng: thuật toán sắp xếp Timsort của Python. Chạy: python nghien_cuu.py"""
import random
import timeit

N = 200000


def time_sorted(data):
    """Thời gian một lần sorted trên data (ms)."""
    return timeit.timeit(lambda: sorted(data), number=3) / 3 * 1000


def main():
    rng = random.Random(1)
    randoms = [rng.randint(0, 10 ** 9) for _ in range(N)]
    sorted_data = sorted(randoms)
    reversed_data = sorted_data[::-1]
    almost_sorted = sorted_data[:]
    for _ in range(N // 100):
        i = rng.randrange(N)
        j = rng.randrange(N)
        almost_sorted[i], almost_sorted[j] = almost_sorted[j], almost_sorted[i]

    print("Đo sorted trên 200.000 số:")
    print(f"Ngẫu nhiên: {time_sorted(randoms):.1f} ms")
    print(f"Đã xếp: {time_sorted(sorted_data):.1f} ms")
    print(f"Xếp ngược: {time_sorted(reversed_data):.1f} ms")
    print(f"Đã xếp, đảo 1%: {time_sorted(almost_sorted):.1f} ms")

    print()
    print("Tính ổn định với điểm bằng nhau:")
    players = [["ShadowFox", 2350], ["Bông", 1980], ["KiraVN", 2350], ["MèoMun", 1520]]
    ranked = sorted(players, key=lambda p: -p[1])
    for p in ranked:
        print(f"{p[0]} - {p[1]} điểm")
    print("ShadowFox đứng trước KiraVN vì đăng ký trước, dù bằng điểm.")


if __name__ == "__main__":
    main()
