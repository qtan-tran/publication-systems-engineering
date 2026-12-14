# Publication Systems Engineering

Bản tiếng Anh của README này: [README.md](README.md).

**Publication Systems Engineering (PSE)** là một phần mềm mã nguồn mở giúp bạn xây dựng một "dây chuyền sản xuất sách" đáng tin cậy, có thể mở rộng và duy trì lâu dài.

Nếu bạn làm trong ngành sách, bạn sẽ quen với quy trình: viết bản thảo, biên tập, dàn trang, in thử, hiệu đính, phát hành. PSE tổ chức toàn bộ quy trình đó thành một vòng đời kỹ thuật có kiểm soát, thay vì mỗi cuốn sách là một bộ file rời rạc, chép đi chép lại:

`nội dung → siêu dữ liệu → cấu hình nhan đề → profile + mô-đun ngữ nghĩa → lõi → dựng sách → QA → proof/phát hành`

Hãy hình dung PSE như một nhà xưởng in số: bạn đưa nội dung vào theo một cấu trúc rõ ràng, nhà xưởng lo phần còn lại (dàn trang, kiểm tra chất lượng, tạo bản in thử, đóng gói bản phát hành), và mỗi lần chạy đều cho ra kết quả giống nhau, kiểm chứng được.

Mục tiêu sản xuất hiện tại được giữ có chủ đích ở phạm vi hẹp: **PDF sẵn sàng đưa xưởng in, dựng bằng LuaLaTeX**, trên Windows, macOS và Linux. LuaLaTeX là bộ máy sắp chữ hiện đại: bạn không cần biết LaTeX để dùng PSE (giải thích ở phần Bắt đầu nhanh bên dưới).

> **Trạng thái — 1.48.0-alpha, bản beta công khai v1.48.0-beta.1 đã phát hành (14/12/2026):** PSE là **phần mềm mã nguồn mở theo giấy phép Apache License 2.0**. Bản beta công khai đầu tiên đã được gắn thẻ trên đúng commit ứng viên, kèm đầy đủ bằng chứng phát hành live: kiểm thử trên Windows/macOS/Linux cho đúng commit, quét bảo mật toàn bộ lịch sử mã nguồn, dựng và triển khai tài liệu. Bề mặt công khai được giữ ổn định ở 6 profiles / 14 mô-đun ngữ nghĩa; giai đoạn này chỉ ổn định và sửa lỗi, trừ khi có văn bản ghi nhận migration để khắc phục lỗi.

## PSE dành cho ai?

- **Biên tập viên và hiệu đính viên** muốn quy trình kiểm tra chất lượng nhất quán cho cả loạt sách, thay vì mỗi cuốn sách một cách làm.
- **Nhân sự dàn trang** muốn một hệ thống dàn trang ổn định, tái sử dụng được, không phải sửa tay từng file cho từng cuốn.
- **Nhà xuất bản độc lập, nhóm xuất bản quy mô nhỏ** cần quy trình chuyên nghiệp mà không có ngân sách cho phần mềm độc quyền.
- **Scholarly editor** (biên tập học thuật, biên tập văn bản có phê bình, biên tập song ngữ) cần các cấu trúc chuyên ngành như apparatus, đối chiếu văn bản, bibliography.
- **Người tự xuất bản** có yêu cầu khắt khe về chất lượng in.
- Và quan trọng: **bạn không cần biết lập trình hay LaTeX** để bắt đầu. Toàn bộ phần hướng dẫn trong wiki đã được viết cho người mới, có bản tiếng Việt.

## Sáu profile được hỗ trợ

Một "profile" là một kiểu trình bày đã thiết kế sẵn. Khi tạo dự án sách, bạn chọn đúng một profile, và PSE lo phần dàn trang theo kiểu đó.

| Profile | Dùng cho | Bản demo PDF |
| --- | --- | --- |
| `academic-monograph` | Chuyên khảo, sách nghiên cứu, sách phi hư cấu có cấu trúc | [PDF](examples/profiles/academic-monograph/output/academic-monograph-demo.pdf) |
| `bilingual-edition` | Sách song ngữ: nguyên văn và bản dịch đặt đối chiếu | [PDF](examples/profiles/bilingual-edition/output/bilingual-edition-demo.pdf) |
| `critical-edition` | Văn bản nguồn có phê bình văn bản hoặc chú giải | [PDF](examples/profiles/critical-edition/output/critical-edition-demo.pdf) |
| `drama` | Kịch và văn bản sân khấu | [PDF](examples/profiles/drama/output/drama-demo.pdf) |
| `edited-collection` | Sách tập thể, nhiều tác giả cộng tác | [PDF](examples/profiles/edited-collection/output/edited-collection-demo.pdf) |
| `literary-fiction` | Tiểu thuyết và văn xuôi tự sự | [PDF](examples/profiles/literary-fiction/output/literary-fiction-demo.pdf) |

Ba profile `basic-book`, `poetry` và `scholarly-edition` không được hỗ trợ. Cấu trúc thơ (`verse-structure`) vẫn dùng được như một mô-đun ngữ nghĩa nếu sách của bạn có phần thơ. Bạn nên xem các bản demo PDF trước khi chọn profile cho dự án của mình.

## PSE giải quyết vấn đề gì?

Những vấn đề quen thuộc với người làm sách, và cách PSE xử lý:

- **Mỗi cuốn sách làm một kiểu:** PSE dùng một kiến trúc lõi dùng chung cho cả series; mỗi cuốn chỉ khác nội dung và cấu hình nhan đề. Sửa một lần, cả series được hưởng.
- **Template rơi rạc, chép đi chép lại:** mọi thứ tái sử dụng được; profile không "sở hữu" nội dung của bạn.
- **Bản thảo chưa xuất bản bị lộ:** quy trình manuscript/proof an toàn theo mặc định; bản thảo không cần rời khỏi máy hay môi trường của bạn (xem mục Bảo mật).
- **Dựng sách "lúc được lúc không":** quy trình build sạch, kết quả có thể tái lập; cùng một nội dung luôn cho ra cùng một bản PDF.
- **Không ai kiểm tra nổi bản in cuối:** máy kiểm tra chất lượng (QA) có các mức chặn rõ ràng, cộng thêm cổng duyệt của con người; bản phát hành chính thức được "đóng dấu" bằng mã băm SHA-256 để kiểm chứng không bị sửa.
- **Profile lấn sang phần an ninh:** profile chỉ phụ trách trình bày; an ninh, QA, phát hành luôn thuộc về lõi.
- **Muốn thêm cấu trúc mới (chú giải, đối chiếu song ngữ, chỉ dẫn...):** các mô-đun ngữ nghĩa có thể kết hợp mà không phải viết lại phần lõi.

## Năng lực hiện có

- `pse new`: tạo khung dự án sách mới với cấu hình an toàn;
- `pse doctor`: kiểm tra máy bạn có đủ yêu cầu chưa, chỉ rõ thiếu gì;
- sáu profile trình bày (xem bảng trên);
- các mô-đun ngữ nghĩa cho: định vị đoạn văn (locator), chú giải học thuật (apparatus), văn bản đa ngôn ngữ, bibliography, chỉ mục, nội dung học thuật, thơ, kịch và văn bản đối chiếu song ngữ;
- bộ phân tích nguồn theo ngữ nghĩa: nội dung được đọc và kiểm tra theo cấu trúc, có vị trí file/dòng/cột để báo lỗi chính xác;
- `pse build` dựng sách, `pse check` chạy kiểm tra chất lượng, kèm QA hình ảnh/hồi quy;
- `pse inspect-output`: kiểm tra mức cơ bản của PDF hoàn chỉnh (siêu dữ liệu, điều hướng, khả năng trích xuất văn bản); đây là kiểm tra cơ bản, không phải chứng nhận accessibility; bằng chứng kiểm tra được gắn vào đúng mã SHA-256 của bản PDF cuối;
- `pse proof`: tạo bản in thử có watermark riêng theo từng người nhận;
- `pse release`: đóng gói bản phát hành chính thức, kèm manifest và kiểm tra toàn vẹn SHA-256; quy trình nâng cấp cục bộ tất định (cùng nội dung luôn cho ra cùng kết quả);
- `pse verify-release`: kiểm tra bản phát hành có bị sửa hay hỏng không;
- `pse contracts`: xem contract/schema đang cài đặt; `pse release-migration`: đánh giá bản phát hành cũ mà không sửa artifact lịch sử; `pse audit-release`: tạo bằng chứng audit riêng, gắn với mã băm của artifact;
- `pse audit-index`: tạo chỉ mục audit gọn, di động cho cả bộ sưu tập các bản phát hành.

Mọi dữ liệu mẫu công khai đều là nội dung tổng hợp, không phải sách thật. PSE không chứa kiến trúc nội bộ riêng tư hay bản thảo chưa phát hành của bất kỳ ai.

## Bạn cần chuẩn bị gì trước khi bắt đầu

Ba thứ, và chỉ cần cài một lần:

1. **Máy tính** chạy Windows, macOS hoặc Linux.
2. **Python 3.11 trở lên.** Python là ngôn ngữ mà công cụ PSE viết bằng. Nó miễn phí, tải tại python.org. Trên Windows, khi cài nhớ chọn "Add python.exe to PATH" để gõ lệnh được ở mọi nơi. Wiki có từng bước với các gói cụ thể: [Cài đặt và kiểm tra PSE](wiki/getting-started/install.md).
3. **Một bản TeX có LuaLaTeX** (TeX Live trên Windows/Linux, MacTeX trên macOS, hoặc MiKTeX). TeX/LaTeX là hệ thống sắp chữ đạt chuẩn xuất bản in, đã được cả ngành dùng mấy chục năm; LuaLaTeX là phiên bản hiện đại hỗ trợ văn bản Unicode (tiếng Việt có dấu hoạt động bình thường). **Bạn không phải học LaTeX:** nội dung sách được viết bằng cấu trúc ngữ nghĩa đơn giản, PSE tự sinh file LaTeX và tự dựng PDF; LaTeX chạy ngầm bên dưới.

Không cần git, không cần tài khoản trả phí, không cần kinh nghiệm dòng lệnh trước đây: các lệnh dưới đây là toàn bộ những gì bạn gõ, và wiki giải thích từng lệnh từng bước.

## Bắt đầu nhanh

Cài PSE từ bản mã nguồn đã tải về máy (giải nén và mở terminal/PowerShell tại thư mục đó):

```text
python -m pip install .
pse doctor
```

Nếu `pse doctor` báo thiếu gì (thường là LuaLaTeX lần đầu), cài theo hướng dẫn nó chỉ ra rồi chạy lại đến khi mọi ô xanh.

Tạo một dự án sách mới trong thư mục riêng, không đưa lên GitHub công khai:

```text
pse new /duong-dan/toi/sach-cua-toi
```

Dựng sách và kiểm tra:

```text
pse build .
pse check . --human
# Khi cần gửi bản in thử cho một người nhận cụ thể (có watermark riêng của người đó):
pse proof . --recipient "Tên người nhận"

# Chỉ sau khi nội dung và dàn trang đã được duyệt:
pse release .
pse verify-release release/<release-id>
```

Nói một câu cho mỗi lệnh: `pse new` tạo khung dự án; `pse build` dựng PDF từ nội dung của bạn; `pse check` chạy toàn bộ kiểm tra chất lượng (cờ `--human` nghĩa là bạn xác nhận đã duyệt phần cần mắt người); `pse proof` tạo bản in thử có dấu riêng để gửi biên tập viên/đối tác mà không lo bản cuối bị lộ tràn lan; `pse release` "đóng dấu" bản phát hành chính thức; `pse verify-release` kiểm tra bản phát hành còn nguyên vẹn.

Để xem một ví dụ hoàn chỉnh, từng lệnh một, áp dụng lên một dự án thật (giáo trình tiếng Hy Lạp cổ năm chương kèm hình minh họa public domain), đọc [A complete worked example](wiki/getting-started/worked-example.md). Dự án demo hoàn chỉnh nằm trong `examples/tutorials/greek-textbook` của repository này.

Xem [Onboarding](docs/workflows/ONBOARDING.md) để đọc workflow đầy đủ. Với kiểm tra PDF hoàn chỉnh, xem [Output inspection and accessibility baseline](docs/getting-started/OUTPUT-INSPECTION-ACCESSIBILITY.md). Bằng chứng audit kiểm được bằng `pse verify-audit-record` / `pse verify-audit-index` và xuất tái lập được bằng `pse export-audit-evidence`; xem [Audit evidence verification and deterministic export](docs/release/AUDIT-EVIDENCE-VERIFICATION-AND-EXPORT.md).

## Ranh giới kiến trúc (đọc khi bạn muốn hiểu sâu)

Hình dung bốn tầng:

- **Lõi (core):** hạ tầng sản xuất dùng chung, phần "nhà xưởng".
- **Profile:** kiểu trình bày, quyết định mỗi trang trông thế nào.
- **Mô-đun ngữ nghĩa:** cấu trúc nội dung có nghĩa (chú giải, bibliography, đối chiếu...) kèm hợp đồng kiểm tra chất lượng.
- **Dự án nhan đề (title project):** chính là cuốn sách của bạn: nội dung chuẩn, siêu dữ liệu, cấu hình riêng.

An ninh, QA, runtime, proof và tính nguồn gốc phát hành luôn thuộc lõi, không bao giờ bị profile/mô-đun nhân bản, để không có hai đường kiểm tra chất lượng khác nhau.

Chi tiết kỹ thuật: [Architecture Specification](docs/architecture/ARCHITECTURE-SPECIFICATION.md), [Profile API](docs/architecture/PROFILE-API-CONTRACT.md), [Semantic Module Architecture](docs/architecture/SEMANTIC-MODULE-ARCHITECTURE.md).

## Mô hình bảo mật

PSE được thiết kế để chạy trong môi trường do chính nhà xuất bản kiểm soát. LuaLaTeX shell escape bị tắt mặc định (không cho phép các file nội dung tự ý chạy lệnh ngoài ý muốn); các file cấu hình YAML và cầu nối siêu dữ liệu được kiểm tra chặt; bản thảo chưa phát hành không cần rời khỏi môi trường của bạn. Watermark riêng theo người nhận trên bản proof là cơ chế **ngăn cản và truy nguyên**, không phải DRM không thể gỡ.

Không bao giờ đính kèm bản thảo chưa phát hành, bản proof, thông tin mật hay dữ liệu sản xuất độc quyền vào issue công khai. Xem [Security](SECURITY.md) và `docs/security/`.

## Triết lý QA và phát hành

Kết quả kiểm tra của máy chia bốn mức, để ai cũng biết việc gì chặn việc gì không:

- `error`: chặn, không cho phát hành;
- `warning`: cảnh báo kỹ thuật, nên xem;
- `review`: phần cần phán đoán của biên tập viên/nhân sự sản xuất (máy không quyết thay);
- `info`: bằng chứng/trạng thái được ghi lại.

Một bản PDF dựng thành công chưa tự động là bản phát hành. Chỉ `pse release` (kèm manifest và mã băm) mới tạo ra ranh giới phát hành chính thức, và `pse verify-release` xác nhận nó còn nguyên vẹn. Cách này về cơ bản giống niêm phong: bản đã phát hành kiểm chứng được từng byte.

## Giấy phép, trích dẫn và ghi công (điều người dùng Việt cần biết)

- **PSE hoàn toàn miễn phí cho mọi người**, kể cả dùng thương mại: PSE là **phần mềm mã nguồn mở phát hành theo giấy phép Apache License 2.0** (văn bản đầy đủ trong [`LICENSE`](LICENSE)). Không có "bản trả phí", không có giấy phép thương mại riêng, không có tầng doanh nghiệp.
- **Nội dung sách của bạn là của bạn.** Bản thảo, bản dịch, hình ảnh, siêu dữ liệu và mọi nội dung xuất bản tạo bằng PSE vẫn hoàn toàn là tài sản của bạn. Phần khung sinh ra vào dự án của bạn (`pse new`) kèm giấy cấp MIT-0, nghĩa là bạn không bị ràng buộc gì.
- **Wiki hướng dẫn** công khai được cấp phép **CC BY 4.0**: bạn được tự do chia sẻ lại tài liệu, với điều kiện ghi nguồn.
- **Tên và nhãn hiệu** "Publication Systems Engineering" không thuộc phạm vi cấp phép, xem [`TRADEMARKS.md`](TRADEMARKS.md).

Các ebook tạo qua pipeline phát hành của PSE mặc định kèm một dòng ghi công lịch sự:

> **Produced with Publication Systems Engineering.**

Đây là mặc định vận hành của framework, **không phải nghĩa vụ pháp lý**: giấy phép Apache-2.0 không yêu cầu ghi công gì cả. Xem [Brand and Attribution](docs/design/BRAND-AND-ATTRIBUTION.md), [Licensing Overview](docs/licensing/OVERVIEW.md), [Legal Architecture](docs/licensing/LEGAL-ARCHITECTURE.md), [Support and Sponsorship](docs/licensing/SUPPORT-AND-SPONSORSHIP.md) và [`LICENSE-STATUS.md`](LICENSE-STATUS.md). Thông tin trích dẫn academic nằm trong [`CITATION.cff`](CITATION.cff).

## Hợp đồng beta-candidate

Bề mặt lệnh/schema công khai được giữ ổn định trong giai đoạn beta, nghĩa là cách dùng bạn học hôm nay không đổi bất chợt. Chi tiết: [Beta Candidate Freeze](docs/beta/BETA-CANDIDATE-FREEZE.md), [Public Beta Checklist](docs/beta/PUBLIC-BETA-CHECKLIST.md), [CLI Compatibility Matrix](docs/reference/CLI-COMPATIBILITY-MATRIX.md), [API & Schema Compatibility](docs/reference/API-SCHEMA-COMPATIBILITY.md), [Compatibility & Migration Policy](docs/architecture/COMPATIBILITY-MIGRATION-POLICY.md), [Support Matrix](docs/reference/SUPPORT-MATRIX.md).

## Đóng góp

PSE theo mô hình maintainer-led và contribution-friendly: mọi đóng góp bên ngoài được chấp nhận theo giấy phép Apache-2.0 (inbound = outbound, đóng góp vào thì theo đúng giấy phép đó) với xác nhận DCO (thêm dòng `Signed-off-by:` vào commit, cách tự do, không cần ký CLA). Bug report nhỏ kèm cách tái tạo bằng dữ liệu tổng hợp, và đề xuất đúng kiến trúc, luôn được chào đón.

Xem [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Nguồn gốc dự án

Publication Systems Engineering là một đóng góp công khai, được phát triển trong bối cảnh rộng hơn của dự án **Marginalia – Trật tự ẩn**. Repository này không chứa kiến trúc riêng tư, mã nguồn theo từng nhan đề, production code hay tài liệu nội bộ của dự án đó.

## Maintainer

Repository được tạo và duy trì bởi **Quoc-Tan Tran**, Open Science Researcher tại Khoa Xã hội học, Đại học Bielefeld.

## Tài liệu

Tài liệu giải thích công khai được duy trì trong [`wiki/`](wiki/index.md) (bản tiếng Việt của site nằm ở phân mục `/vi/`). Các hợp đồng kỹ thuật nằm trong [`docs/`](docs/).
