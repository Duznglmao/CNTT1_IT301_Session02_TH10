"""Chương trình menu dòng lệnh bảng xếp hạng Liên Quân. Chạy: python main.py"""
from xep_hang import make_players, top_fast, rank_fast, find_player, apply_match, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GARENA LIÊN QUÂN - BẢNG XẾP HẠNG MÙA 30 =====")
    print("1. Xem top k")
    print("2. Cập nhật điểm sau trận")
    print("3. Tra cứu hạng")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


def top_menu(players):
    """Chức năng 1: hỏi k (số nguyên dương), in top k "<hạng>. <tên> - <điểm> điểm"."""
    k_text = input("Số người: ")
    try:
        k = int(k_text)
    except ValueError:
        print("Lỗi: Số người phải là số nguyên dương")
        return
    if k <= 0:
        print("Lỗi: Số người phải là số nguyên dương")
        return

    for i, p in enumerate(top_fast(players, k), 1):
        print(f"{i}. {p[0]} - {p[1]} điểm")


def match_menu(players):
    """Chức năng 2: hỏi tên và điểm trận; in điểm mới và hạng mới, hoặc "Lỗi: <thông báo>"."""
    name = input("Tên người chơi: ")
    delta_text = input("Điểm trận (+/-): ")

    try:
        player = apply_match(players, name, delta_text)
    except ValueError as error:
        print("Lỗi:", error)
        return

    rank = rank_fast(players, player[0])
    print(f"{player[0]} có {player[1]} điểm, hạng {rank}/{len(players)}.")


def rank_menu(players):
    """Chức năng 3: hỏi tên, in "Hạng của <tên>: <h>/<n> (<điểm> điểm)." hoặc "Không có người chơi <tên>"."""
    name = input("Tên người chơi: ")
    player = find_player(players, name)
    if player is None:
        print(f"Không có người chơi {name.strip()}")
        return

    rank = rank_fast(players, player[0])
    print(f"Hạng của {player[0]}: {rank}/{len(players)} ({player[1]} điểm).")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian tra hạng của bản cũ và bản mới với n = 500, 1.000, 2.000."""
    print("n | bản cũ (ms) | bản mới (ms)")
    for n, ms_old, ms_new in benchmark(SIZES):
        print(f"{n} | {ms_old:.1f} | {ms_new:.2f}")


def main():
    """Menu do-while mô phỏng bằng while True, điều kiện thoát đặt cuối thân lặp."""
    players = make_players()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")

        match choice:
            case "1":
                top_menu(players)
            case "2":
                match_menu(players)
            case "3":
                rank_menu(players)
            case "4":
                benchmark_menu()
            case "5":
                print("Đã khóa bảng xếp hạng. GG!")
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        if choice == "5":
            break


if __name__ == "__main__":
    main()
