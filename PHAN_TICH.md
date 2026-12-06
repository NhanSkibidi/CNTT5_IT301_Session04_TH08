Phân tích và thiết kế: gợi ý combo GrabFood

1. Input / Output của từng chức năng

Chức năng 1 (Xem thực đơn):
- Không cần nhập thêm dữ liệu, in toàn bộ 7 món mẫu dạng <mã> | <tên món> | <giá>.

Chức năng 2 (Gợi ý combo sát ngân sách):
- Nhập ngân sách (chuỗi đổi sang số nguyên từ 10.000 đến 2.000.000 đồng).
- Khi hợp lệ: tìm combo khác rỗng có tổng giá lớn nhất không vượt ngân sách (nếu cùng tổng thì ưu tiên ít món hơn, vẫn bằng thì ưu tiên món đứng trước trong thực đơn), in Combo <tổng> (<k> món): <tên món 1>, <tên món 2>...
- Trong các bẫy: nếu ngân sách nhỏ hơn món rẻ nhất thì in Không có món nào vừa ngân sách. (nếu gọi hàm trực tiếp với ngân sách nhỏ như 5.000đ cho 1 món Trà đá thì in Combo 5.000đ (1 món): Trà đá). Nếu ngân sách ngoài 10.000-2.000.000 hoặc không phải số nguyên thì in Lỗi: Ngân sách phải là số nguyên từ 10.000 đến 2.000.000.

Chức năng 3 (Đếm số combo trong ngân sách):
- Nhập giải pháp (1 hoặc 2) và ngân sách (chuỗi số nguyên từ 10.000 đến 2.000.000).
- Khi hợp lệ: in Có <số combo> combo trong <ngân sách>. (combo rỗng không được tính; không làm đổi thực đơn gốc).
- Trong các bẫy: menu phụ sai in Lựa chọn không hợp lệ.; ngân sách sai in Lỗi: Ngân sách phải là số nguyên từ 10.000 đến 2.000.000.

Chức năng 4 (Đo so sánh hai giải pháp):
- Không cần nhập thêm dữ liệu, đo hai hàm đếm trên thực đơn giả lập 16, 18, 20 món với ngân sách 150.000đ và in bảng số món | giải pháp 1 (ms) | giải pháp 2 (ms).

Chức năng 5 và menu chính:
- Chọn 5 in Chúc ngon miệng! rồi dừng. Chọn ngoài 1-5 in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. rồi lặp lại hỏi tiếp.

2. Luồng chương trình

Bước 1: Nạp thực đơn mẫu gồm 7 món từ make_menu() và trích riêng list giá.
Bước 2: Lặp in menu chính 5 mục và đọc lựa chọn.
Bước 3: Chọn 1 thì in toàn bộ thực đơn.
Bước 4: Chọn 2 thì đọc và kiểm tra ngân sách qua parse_budget, gọi best_combo tìm tập món sát ngân sách nhất rồi in ra.
Bước 5: Chọn 3 thì chọn giải pháp 1 hoặc 2, đọc ngân sách hợp lệ rồi đếm số combo khác rỗng không vượt ngân sách.
Bước 6: Chọn 4 thì chạy benchmark so sánh tốc độ hai giải pháp với 16, 18, 20 món.
Bước 7: Chọn 5 thì chào kết thúc và thoát; chọn sai thì báo lỗi rồi quay lại Bước 2.

3. Hai giải pháp đếm combo

Giải pháp 1 (Duyệt toàn bộ tập con bằng đệ quy):
- Ý tưởng: Với mỗi món ở vị trí idx, thử cả 2 nhánh: không chọn món đó và chọn món đó, chỉ tới khi đi hết tất cả n món mới kiểm tra tổng tiền <= budget để cộng 1, cuối cùng trừ đi 1 (tập rỗng).
- Cây lời gọi minh họa với 3 món giá [50, 30, 20] và ngân sách 60 (mỗi nút ghi (idx, tổng)):
  (0, 0)
    không chọn 50 -> (1, 0)
      không chọn 30 -> (2, 0)
        không chọn 20 -> (3, 0) [tổng 0 <= 60: +1, nhưng đây là tập rỗng]
        chọn 20       -> (3, 20) [20 <= 60: +1]
      chọn 30       -> (2, 30)
        không chọn 20 -> (3, 30) [30 <= 60: +1]
        chọn 20       -> (3, 50) [50 <= 60: +1]
    chọn 50       -> (1, 50)
      không chọn 30 -> (2, 50)
        không chọn 20 -> (3, 50) [50 <= 60: +1]
        chọn 20       -> (3, 70) [70 > 60: +0]
      chọn 30       -> (2, 80)
        không chọn 20 -> (3, 80) [80 > 60: +0]
        chọn 20       -> (3, 100) [100 > 60: +0]
  Tổng số lá đếm được là 5, trừ 1 tập rỗng còn 4 combo hợp lệ ({20}, {30}, {30, 20}, {50}).
- Số tập món phải xét với n món: Giải pháp 1 luôn rẽ đủ 2 nhánh ở mọi tầng nên bắt buộc xét toàn bộ 2^n tập món dù tổng đã vượt ngân sách từ lâu.
- Mã giả:
  hàm dfs(idx, tong):
      nếu idx == n thì trả về (1 nếu tong <= budget ngược lại 0)
      trả về dfs(idx + 1, tong) + dfs(idx + 1, tong + prices[idx])
  kết quả = dfs(0, 0) - 1

Giải pháp 2 (Sắp xếp tăng dần + cắt nhánh + gộp nhánh + ghi nhớ trạng thái):
- Ý tưởng: Sao chép và sắp xếp list giá tăng dần (không làm đổi list gốc), tính sẵn tổng hậu tố suffix_sum[idx] là tổng giá các món từ idx đến cuối. Trong đệ quy dfs(idx, rem) với rem là ngân sách còn lại, kết hợp cắt nhánh khi món rẻ nhất còn lại đã vượt rem, gộp nhanh cả cây con khi đủ tiền mua hết phần còn lại, và dùng bảng ghi nhớ memo cho từng cặp (idx, rem).
- Những nhánh nào được bỏ qua và vì sao vẫn đúng:
  + Nhánh cắt 1 (rem < sorted_prices[idx]): Vì danh sách đã xếp tăng dần nên sorted_prices[idx] là món rẻ nhất trong các món còn lại. Nếu món rẻ nhất này cũng đắt hơn số tiền còn lại rem thì không thể chọn thêm bất kỳ món nào từ idx trở đi nữa, chỉ có đúng 1 cách là dừng luôn (giữ tập món đang có), bỏ qua toàn bộ cây con phía dưới mà vẫn đúng 100%.
  + Nhánh gộp 2 (suffix_sum[idx] <= rem): Nếu tổng tiền của tất cả n - idx món còn lại vẫn không vượt rem thì mọi cách chọn hay không chọn từng món trong n - idx món này đều chắc chắn hợp lệ. Thay vì rẽ tiếp 2^(n - idx) nhánh con, ta trả về ngay 2^(n - idx) (1 << (n - idx)).
  + Nhánh ghi nhớ (state = (idx, rem) đã có trong memo): Nhiều cách chọn các món phía trước có thể có cùng tổng tiền nên rơi về cùng một số tiền còn lại rem ở cùng vị trí idx. Khi đó chỉ cần lấy kết quả đã lưu trong memo thay vì tính lại.
- Mã giả:
  sorted_prices = bản sao đã sắp xếp tăng dần của prices
  tính suffix_sum[idx] = tổng sorted_prices[idx..n-1]
  memo = từ điển rỗng
  hàm dfs(idx, rem):
      nếu idx == n hoặc rem < sorted_prices[idx] thì trả về 1
      nếu suffix_sum[idx] <= rem thì trả về 2^(n - idx)
      nếu (idx, rem) có trong memo thì trả về memo[(idx, rem)]
      kq = dfs(idx + 1, rem) + dfs(idx + 1, rem - sorted_prices[idx])
      lưu memo[(idx, rem)] = kq rồi trả về kq
  kết quả = dfs(0, budget) - 1

4. So sánh hai giải pháp và lựa chọn

Phiên bản Python và máy đo: Python 3.12.10 trên Windows (đo bằng hàm benchmark của bài với ngân sách 150.000đ).

Kết quả đo thực tế:
- 16 món: Giải pháp 1 mất 7.3 ms | Giải pháp 2 mất 0.05 ms
- 18 món: Giải pháp 1 mất 30.4 ms | Giải pháp 2 mất 0.06 ms
- 20 món: Giải pháp 1 mất 119.6 ms | Giải pháp 2 mất 0.09 ms

So sánh 5 tiêu chí:
- Tốc độ (số đo): Giải pháp 1 có độ phức tạp O(2^n), cứ thêm 2 món thời gian tăng gấp 4 lần (từ 7.3 ms lên 30.4 ms rồi 119.6 ms). Giải pháp 2 chỉ mất dưới 0.1 ms ở 20 món và chạy 40 món với ngân sách 200.000đ chỉ trong vài chục mili giây (dưới 1 giây).
- Bộ nhớ phụ: Giải pháp 1 chỉ tốn O(n) cho call stack. Giải pháp 2 tốn thêm bảng memo O(n * số mức rem khác nhau) và mảng suffix_sum O(n).
- Độ sâu đệ quy: Cả hai giải pháp đều có độ sâu đệ quy tối đa đúng bằng n tầng (với 40 món chỉ 40 tầng, rất an toàn).
- Độ dễ đọc: Giải pháp 1 ngắn và trực diện nhất. Giải pháp 2 dài hơn một chút vì cần sắp xếp bản sao giá, tính suffix_sum và lưu memo, nhưng từng điều kiện dừng đều rất rõ nghĩa.
- Phù hợp thực đơn 40 món: Giải pháp 1 phải duyệt 2^40 (hơn 1.000 tỷ nhánh), mất hàng giờ hoặc hàng ngày nên không thể dùng được. Giải pháp 2 giải quyết 40 món trong tích tắc.

Lựa chọn và lý do:
Chọn Giải pháp 2 cho bài toán thực tế (40 món) vì tốc độ nhanh hơn hàng nghìn lần so với Giải pháp 1, đáp ứng tốt giới hạn dưới 1 giây của chuỗi cửa hàng mà vẫn giữ nguyên cấu trúc đệ quy và không làm thay đổi danh sách giá gốc.
