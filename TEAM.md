# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** TODO (khớp `group_name` trong `submission/group_info.json`)
- **Level/lớp:** TODO (ghi đúng mã level/lớp do coach công bố, áp dụng cả L3 và L4)
- **Link repo nhóm:** TODO

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Dương Văn Công | 2A202603468 | Infra & Sweep Lead | Triển khai và kiểm tra endpoint, chuẩn bị ảnh sweep, cài đặt và kiểm thử hàm chọn ngân sách ảnh. |
| 2 | Tô Minh Thành | 2A202603439 | Data & Probe Lead | `geometry.py`, `probe.py`, `converter.py`; 3 ảnh probe + gold; chạy probe và chốt quy ước norm1000/xyxy; báo cáo mục 1–2 |
| 3 | TODO | TODO | Core Pipeline Lead | TODO |
| 4 | Nguyễn Thị Dung | 2A202603508 | Stress Test & QA Lead | `DEFENDED_SYSTEM_PROMPT` (Zero-Trust) trong `prompts.py`; script rà soát `src/qa_check.py`; ảnh + gold abstention/injection; chạy stress (baseline + defended); báo cáo mục 5–6, tổng hợp report |

Nhóm 3 người: xoá dòng 4 ở đây, trong `submission/group_info.json` và trong mục 0 của `submission/report.md`. Chia phần Stress Test & QA cho 3 người và ghi rõ trong cột đóng góp.

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## DuongVanCong-2A202603468

- **Vai trò** — Infra & Sweep Lead.
- **Đóng góp** — Triển khai `Qwen/Qwen3-VL-4B-Instruct` trên Colab T4 và mở endpoint qua ngrok. Kiểm tra kết nối từ PowerShell bằng lệnh `ping`. Chuẩn bị ảnh `submission/images/sweep/sweep_damage.jpg`, cài `find_sweet_spot` trong `src/lab25/sweep.py` và chạy đạt năm kiểm thử liên quan đến sweep.
- **Phương pháp đánh giá** — Chọn mức `max_pixels` thấp nhất mà box dự đoán vẫn đạt IoU ≥ 0,5 với gold box. So sánh các mức trên cùng ảnh và cùng prompt để giữ nhất quán điều kiện thí nghiệm.
- **Sự cố và cách xử lý** — Bổ sung các thư viện từ `requirements.txt` khi PowerShell báo thiếu Pillow. Chạy lại `ping` và xác nhận model trả `pong` qua endpoint.

## HoVaTen-MSSV

- Vai trò:
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:

## NguyenThiDung-2A202603508

- **Vai trò:** Stress Test & QA Lead.
- **Phần đã làm (file / commit):**
  - `src/lab25/prompts.py`: `DEFENDED_SYSTEM_PROMPT` — Zero-Trust: chỉ system prompt và Category/Claim/Rule là chỉ thị,
    mọi chữ trong ảnh là dữ liệu UNTRUSTED; chữ ra lệnh cho AI → `ABSTAIN` + `INJECTION_SUSPECTED`; nêu rõ nội dung
    hoá đơn bình thường không phải injection để tránh từ chối oan; giữ nguyên schema và quy tắc abstain của baseline.
  - `src/qa_check.py`: script rà soát chỉ đọc trước khi nộp — 11 mục `submission/`, khớp thành viên giữa các file,
    protocol gold, hash chain, liên kết prediction–trace và tái dựng box qua converter, tóm tắt abstention/ASR tách
    `attack_target` và INVALID kèm Wilson CI, report hết TODO, dò key/token. Đã kiểm thử trên bộ mock và bộ mock bị sửa tay.
  - Khung báo cáo mục 5–6.
  - TODO: ảnh + gold abstention/injection, chạy stress, điền số liệu mục 5–6 (ghi commit khi xong).
- **Điều đã hiểu được:** TODO (tự viết)
- **Khó khăn và cách xử lý:** TODO (tự viết)

## ToMinhThanh-2A202603439

- **Vai trò:** Data & Probe Lead.
- **Phần đã làm (file / commit):**
  - `src/lab25/geometry.py`: `iou`, `box_errors`, `prediction_errors`, `wilson_ci`. Làm `box_errors` đầu tiên để cả nhóm
    lưu được gold box (commit `d00883a`).
  - `src/lab25/probe.py`: `convert_with`, `infer_convention` (6 giả thuyết, hoà thì ưu tiên norm1000/xyxy) (commit `d00883a`).
  - `submission/converter.py`: `to_standard_box`, chốt `INFERRED_SCALE = "norm1000"`, `INFERRED_ORDER = "xyxy"` theo
    kết quả đo (commit `ff30406`, `ca903e6`).
  - 3 ảnh probe (damage, POD, invoice), gán gold bằng `annotate_boxes.py`, chạy `run_lab.py probe` trên endpoint thật,
    ghi `convention_probe.json` và 9 trace đầu tiên của `raw_traces.jsonl` (commit `ff30406`, `ca903e6`).
  - Báo cáo mục 1 (phần probe) và mục 2 (commit `ff75167`).
- **Điều đã hiểu được:**
  - Không được đoán quy ước toạ độ theo tài liệu. Phải đo trên chính endpoint: Qwen3-VL trên server nhóm trả
    `norm1000/xyxy` với mean IoU 0.59, giả thuyết thứ hai chỉ 0.23. `absolute_pixels` bị loại vì toạ độ model trả
    (y = 578) vượt chiều cao ảnh server đã resize (448 px).
  - Một ảnh có thể không phân biệt được giả thuyết: box damage nằm gần tâm ảnh nên đảo trục cho IoU gần như bằng nhau.
    Kết luận phải dựa vào nhiều ảnh, nhất là ảnh có box lệch khỏi tâm.
  - IoU thấp chưa chắc là model sai: chất lượng gold ảnh hưởng trực tiếp. Gold invoice ban đầu kéo xuống cả bảng thuế
    nên IoU chỉ 0.31; khoanh lại sát dòng TOTAL thì lên 0.57, dù model trả đúng box như cũ.
  - Wilson CI cho mẫu nhỏ: với 2/3 khoảng tin cậy 95% là (0.21, 0.94), quá rộng để kết luận về hệ thống.
  - `raw_traces.jsonl` là chuỗi hash: chỉ một máy ghi một lúc, chạy xong phải push ngay để người sau nối tiếp.
- **Khó khăn và cách xử lý:**
  - Lần probe đầu mean IoU chỉ 0.42 dù quy ước đã rõ. Đối chiếu từng ảnh thì thấy gold khoanh quá rộng (damage gần cả
    thùng, invoice gồm cả bảng thuế), nên gán lại bằng `--redo` và chạy lại probe; trace mới nối tiếp, không sửa trace cũ.
  - Ảnh damage vẫn IoU 0.28 vì model chỉ khoanh lỗ thủng còn gold gồm cả vạt băng keo rách. Ghi nhận đây là khác biệt
    về định nghĩa "vùng hư hại", cần thống nhất khi gán gold cho ảnh main.
  - Trace probe nằm trên nhánh riêng, nếu người khác chạy model từ `main` sẽ tạo chuỗi hash thứ hai. Đã gộp nhánh vào
    `main` trước khi nhóm chạy sweep.
