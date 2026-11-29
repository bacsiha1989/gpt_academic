# MD Academic

Bản tùy biến từ [GPT Academic](https://github.com/binary-husky/gpt_academic), mã nguồn nhánh `master` tại commit `d6bde0fa54373309bd05823a49bda8da019d2c77`. Giữ nguyên giấy phép GPL-3.0 trong `LICENSE` và thông tin tác giả của dự án gốc.

## Trạng thái

Đã Việt hóa các nhãn chính của màn hình nhập, tải tệp, chọn mô hình và một số thiết lập; đổi tên thành MD Academic và bổ sung lời nhắc học thuật bằng tiếng Việt. Nhiều tên nút, tiện ích, hộp thoại, thông báo lỗi và nội dung xử lý trong dự án gốc vẫn bằng tiếng Trung hoặc tiếng Anh. Đây là bản chuyển ngữ bước đầu, chưa phải bản Việt hóa toàn diện. Các chức năng chưa được kiểm thử khi chạy.

## Cài đặt và khởi động

Cần Python 3.10 và kết nối mạng để cài thư viện. Tệp `requirements.txt` gốc tham chiếu một bản Gradio tùy biến được tải từ `public.agent-matrix.com`; cần thẩm định nguồn và tính tương thích trước khi cài trong môi trường thực tế. Trong môi trường ảo sau khi đã kiểm tra các phụ thuộc:

```sh
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Tạo `config_private.py` tại thư mục dự án để cấu hình riêng, chẳng hạn:

```python
API_KEY = "điền khóa API của anh"
LLM_MODEL = "tên mô hình được nhà cung cấp hỗ trợ"
WEB_PORT = 7860
```

Không chia sẻ hoặc đưa khóa API lên kho mã nguồn. Xem `config.py` để chọn nhà cung cấp và thiết lập tương ứng. Danh sách mô hình của bản gốc có thể đã cũ, cần xác nhận mô hình đang còn hoạt động với nhà cung cấp trước khi sử dụng.

Sau khi cài xong:

```sh
python main.py
```

Giữ cửa sổ Terminal đang chạy và mở `http://localhost:7860`. Nếu cổng 7860 đang được ứng dụng khác sử dụng, đổi `WEB_PORT` trong `config_private.py`. Chỉ truy cập được khi ứng dụng đã khởi động thành công.

## Lưu ý khi dùng cho y khoa

Kết quả AI có thể sai hoặc bịa nguồn. Kiểm tra bài gốc và hướng dẫn chuyên môn; không nhập thông tin nhận diện người bệnh nếu chưa xác định rõ cách xử lý và nơi dữ liệu được gửi. Bản này chưa được thẩm định lâm sàng.
