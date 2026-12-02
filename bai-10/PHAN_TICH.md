# Phân tích và thiết kế: bảng xếp hạng Liên Quân

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | k người (nguyên dương) | "Bảng xếp hạng top k:" rồi từng dòng "1. ShadowFox - 2500 điểm" | k không nguyên dương: "Lỗi: Số người phải là số nguyên dương". k lớn hơn số người: in hết bảng. Chọn sai submenu: "Lựa chọn không hợp lệ." |
| 2 | Tên người chơi (chuỗi), điểm trận (số nguyên -100..100) | "KiraVN có 2400 điểm, hạng 2/6." | Tên không có: "Lỗi: Không có người chơi Akuma". Điểm ngoài -100..100 hoặc là chữ/thập phân: "Lỗi: Điểm trận phải là số nguyên từ -100 đến 100" |
| 3 | Tên người chơi (chuỗi) | "Hạng của ShadowFox: 1/6 (2500 điểm)." | Không tìm thấy: in "Không có người chơi Akuma" |
| 4 | Không nhập gì | Bảng "n \| bản cũ (ms) \| bản mới (ms)" | Không có bẫy |
| Menu chính | Một dòng chữ | Chọn 1-5, quay lại menu sau mỗi chức năng; 5 thoát | Ngoài 1-5: "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." |

## 2. Phân tích bản cũ

| Hàm | Việc làm | Số bước theo n | Big-O |
|---|---|---|---|
| top_slow | Mỗi vòng tìm max trong bản copy rồi pop ra, lặp k lần | n + (n-1) + ... ≈ n·k; dựng cả bảng là n(n+1)/2 | O(n²) |
| rank_slow | Gọi top_slow dựng lại cả bảng (k = n) rồi tìm tên tuyến tính | n(n+1)/2 + n | O(n²) |

Điểm vô lý: tra hạng một người đắt bằng dựng cả bảng, vì rank_slow sắp xếp lại toàn bộ rồi mới tìm tên.

## 3. Thiết kế bản mới; bằng điểm

top_fast: ranked = sorted(players, key=lambda p: -p[1]) rồi cắt k phần tử, O(n log n). Yêu cầu "bằng điểm thì ai đăng ký trước xếp trước" khớp đúng với tính ổn định của sort Python: hai người cùng điểm giữ nguyên thứ tự trong danh sách đăng ký, giống cách top_slow luôn nhặt max xuất hiện trước.

rank_fast: không sort. Một lượt duyệt tìm bản ghi người cần tra, một lượt đếm số người xếp trên: người điểm cao hơn, cộng thêm người bằng điểm nhưng đăng ký trước (dùng cờ reached_target đánh dấu đã đi qua người cần tra). Hạng = số đếm + 1. O(n), đủ nhanh cho bảng vài nghìn người với mỗi trận tra một lần.

## 4. Big-O và số đo

Phiên bản Python, máy đo: Python 3.14, laptop i5-13420H.

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 500 | 6,7 | 0,06 |
| 1.000 | 27,9 (x4,2) | 0,12 (x1,9) |
| 2.000 | 115,6 (x4,1) | 0,24 (x2,1) |

n gấp đôi, bản cũ lâu gấp bốn (đúng O(n²)), bản mới lâu gấp hai (O(n)). Ở 2.000 người chênh lệch khoảng 480 lần.

## Nghiên cứu mở rộng

| Dữ liệu 200.000 số | Thời gian sorted (ms) |
|---|---|
| Ngẫu nhiên | 52,9 |
| Đã xếp | 6,7 |
| Xếp ngược | 5,9 |
| Đã xếp, đảo 1% | 15,1 |

Tính ổn định và Timsort: sort của Python là ổn định, phần tử bằng khóa giữ nguyên thứ tự ban đầu, nhờ đó top_fast thỏa luật bằng điểm theo thứ tự đăng ký mà không cần điều kiện phụ. Timsort nhanh trên dữ liệu đã sắp xếp vì nó tìm các đoạn đã xếp sẵn (run) rồi merge: list đã xếp chỉ là một run nên duyệt O(n); list xếp ngược được nhận ra và đảo lại, cũng O(n), nên còn nhanh hơn ngẫu nhiên (52,9 ms); đảo 1% tạo vài chục run nhỏ, merge vẫn rẻ (15,1 ms).

Nguồn đã đọc:

1. Python Sorting HOWTO — https://docs.python.org/3/howto/sorting.html (tính ổn định, key function)
2. Wikipedia — Timsort — https://en.wikipedia.org/wiki/Timsort (run detection, O(n) với dữ liệu đã xếp)
