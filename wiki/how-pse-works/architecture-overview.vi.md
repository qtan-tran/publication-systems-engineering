---
title: PSE hoạt động thế nào
description: Hiểu các tầng lõi, hồ sơ, mô-đun ngữ nghĩa và trình bày trong PSE.
---

# Tổng quan kiến trúc

PSE tách ba mối quan tâm: **lõi** dùng chung, các **mô-đun ngữ nghĩa** tái sử dụng, và các **hồ sơ** theo loại ấn phẩm. Cấu hình dự án chọn tính năng được hỗ trợ nào đang hoạt động cho một cuốn sách cụ thể.

Một mô-đun ngữ nghĩa sở hữu nghĩa và dữ liệu ổn định. Một hồ sơ sở hữu trình bày. Chẳng hạn, danh tính người đóng góp là dữ liệu ngữ nghĩa dùng lại được; cách tên người đóng góp xuất hiện dưới tiêu đề một chương trong một sách biên soạn thuộc về hồ sơ edited-collection.

## Chu trình sản xuất ấn phẩm

PSE coi việc sản xuất ấn phẩm là một chu trình được kỹ thuật hóa thay vì một tập mẫu dùng một lần:

`nội dung → siêu dữ liệu → cấu hình nhan đề → hồ sơ + mô-đun ngữ nghĩa → lõi → tạo lập → QA → bản đọc soát/phát hành`

1. Bạn viết bản thảo **nguồn ngữ nghĩa**: các lệnh PSE mô tả cấu trúc (chương, người nói, dòng thơ, khảo chú, văn bản song song) mà không có định dạng thị giác nào.
2. **Bộ phân tích không thực thi** đọc nguồn với vị trí dòng chính xác; không có gì trong bản thảo được thực thi.
3. Bộ phân giải phối các **mô-đun ngữ nghĩa** đang hoạt động với **hồ sơ** đã chọn.
4. **Lõi cộng LuaLaTeX** tạo PDF sẵn sàng in.
5. **QA và đọc soát bởi con người** chốt kết quả (`pse check`, `pse check --human`, `pse inspect-output`).
6. **Phát hành** mang tính tất định: thăng cấp kèm bảng kê và tính toàn vẹn SHA-256, bản đọc soát có mực nước cho người nhận (`pse proof`), và kiểm chứng chống can thiệp (`pse verify-release`).

## Các thành phần nằm ở đâu

| Tầng | Vị trí | Sở hữu |
| --- | --- | --- |
| Lõi | `core/` | cấu trúc LuaLaTeX dùng chung và hợp đồng trình bày tích hợp |
| Hồ sơ | `profiles/` | sáu hồ sơ trình bày cùng các chỉ mô tả `presentation.json` |
| Schema | `schema/` | schema biểu diễn trung gian ngữ nghĩa và schema hồ sơ trình bày |
| Giao diện dòng lệnh | `tools/pse_cli/` | `pse new`, `pse doctor`, `pse build`, `pse check`, `pse proof`, `pse release`, `pse verify-release` |
| Hợp đồng nhà phát triển | `docs/architecture/` | quyết định kiến trúc và các hợp đồng chi tiết |

## Nguyên tắc thiết kế

- **Nghĩa tách rời trình bày.** Thay đổi trình bày có thể sắp chữ lại cả cuốn sách, nhưng không bao giờ được viết lại ID ổn định, quan hệ người đóng góp, tên dòng khảo chú hay đối chiếu văn bản song song. Xem [hệ thống trình bày](presentation-system.md).
- **Chặn mặc định.** Cấu hình sai hoặc mâu thuẫn sinh lỗi tường minh, không bao giờ nhép hình thức ngầm.
- **Khả năng tái tạo.** Tạo lập sạch, phát hành tất định và sản phẩm ràng buộc mã băm giữ mọi PDF đã xuất bản đều kiểm chứng được.
- **Bề mặt bị khóa.** Giai đoạn ổn định hiện thời giữ sáu hồ sơ và mười bốn mô-đun ngữ nghĩa; tính năng mới chờ gỡ chốt.

Về hợp đồng chi tiết cho nhà phát triển, xem `/docs/architecture/`.
