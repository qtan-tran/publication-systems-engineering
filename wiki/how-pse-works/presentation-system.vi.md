# Hệ thống trình bày của PSE

PSE giữ sự phân biệt giữa **cuốn sách của bạn chứa gì** và **vật liệu ấy trông thế nào trên trang**. Một người đóng góp, chương, dòng thơ, định vị, đối chiếu bản dịch hay ghi chú khảo chú giữ danh tính ngữ nghĩa của nó kể cả khi trình bày thay đổi.

## Một hợp đồng, hai bề mặt đồng bộ

Mỗi hồ sơ sách mang một chỉ mô tả `presentation.json` viết theo schema công khai `presentation-profile-1.0`. Chỉ mô tả ghi lại tám chiều trình bày:

1. preset (bộ đặt trước)
2. phân cấp
3. siêu dữ liệu đơn vị ấn phẩm
4. hệ thống trang
5. vật liệu bên
6. khảo chú
7. trình bày định vị
8. trình bày văn bản song song

Gói hồ sơ sau đó gọi `\PSEConfigureIntegratedPresentation` trong TeX với cùng tám giá trị, và lõi cung cấp các bộ truy xuất chỉ đọc như `\PSEPresentationPreset`, `\PSEPresentationGridMode` và `\PSEPresentationApparatusMode`. Chỉ mô tả JSON phục vụ CLI và công cụ; môi trường TeX thấy cùng hợp đồng đó.

## Hồ sơ phối hợp, không lập trình lại

Chỉ mô tả nêu cách hồ sơ kỳ vọng các tính năng đang hoạt động được trình bày; nó không kích hoạt mô-đun ngữ nghĩa. Một ấn bản khảo cứu có thể khai báo phân cấp gọn, lưới học thuật bất đối xứng, vật liệu ở lề ngoài, định vị chính hiển thị và khảo chú đa dòng. Một hồ sơ văn học có thể giữ dòng truyện kể làm chính và hoãn các cấu trúc học thuật chuyên biệt. Cả hai vẫn dùng cùng ranh giới khung.

Vì chỉ mô tả không phải cấu hình ngữ nghĩa, `pse check` chặn mặc định khi một trình bày đòi hỏi tính năng đã bị vô hiệu, chẳng hạn khảo chú đa dòng khi thiếu mô-đun `apparatus`.

## Thanh tra hợp đồng

`pse profiles --presentation` in hợp đồng trình bày cho mọi hồ sơ đã đăng ký. `pse profiles --presentation --json` trả về cùng các chỉ mô tả đó cho công cụ.

## Quy tắc ổn định

Đổi trình bày hồ sơ có thể đổi phân trang, thiết kế chữ, lề hay cách xử lý thị giác của vật liệu học thuật. Nó không bao giờ được lặng lẽ viết lại ngữ nghĩa bản thảo, ID ổn định, quan hệ người đóng góp, tên dòng khảo chú hay đối chiếu văn bản song song.

Về vai trò của từng chiều trong cuốn sách hoàn chỉnh, xem mục [tính năng sách](../book-features/index.md). Về mô hình tầng rộng hơn, xem [tổng quan kiến trúc](architecture-overview.md).
