# Use case: CI/CD cho một API demo

## Thông tin chung
- **Tên use case:** Tự động kiểm thử và triển khai API khi có thay đổi code
- **Mục tiêu:** Mỗi thay đổi code được kiểm tra tự động trước khi merge, và code đã merge vào `main` được deploy lên môi trường chạy thật mà không cần thao tác thủ công.
- **Công cụ:** GitHub Actions, Docker, GitHub Container Registry (ghcr.io), Render (hoặc Railway/Fly.io)
- **Ứng dụng demo:** API ghi chú đơn giản viết bằng Flask, gồm endpoint `GET /health` và `POST /notes`, kèm 3–5 unit test

## Tác nhân
- **Developer:** viết code, tạo Pull Request (PR), merge vào `main`
- **GitHub Actions:** chạy pipeline CI và CD
- **Môi trường deploy:** nền tảng hosting nhận image và chạy app

## Tiền điều kiện
- Repo GitHub đã có code app và test chạy được ở máy local.
- Đã có `Dockerfile` build được image.
- Đã tạo tài khoản trên nền tảng hosting và kết nối với repo.
- Đã lưu các secret cần thiết (ví dụ API key của nền tảng hosting) trong GitHub Secrets.

## Luồng chính
1. Developer tạo branch mới, sửa code và push lên GitHub.
2. Developer mở Pull Request vào `main`.
3. GitHub Actions tự động chạy job **CI**:
   1. Checkout code.
   2. Cài Python và dependency.
   3. Chạy lint.
   4. Chạy unit test.
4. Tất cả bước đều pass, PR hiển thị dấu tích xanh.
5. Developer (hoặc người review) merge PR vào `main`.
6. GitHub Actions chạy job **CD**:
   1. Build Docker image.
   2. Push image lên ghcr.io với tag là commit SHA.
   3. Kích hoạt deploy trên nền tảng hosting.
7. Developer mở URL của app và gọi `GET /health`, nhận về trạng thái `ok`.

## Luồng thay thế

**A. Test fail ở bước CI (bước 3.4)**
- Pipeline dừng và PR hiển thị dấu X đỏ.
- Nút merge bị khóa nếu đã bật branch protection.
- Developer xem log trong tab Actions, sửa code, push lại. Pipeline chạy lại từ đầu.

**B. Deploy fail ở bước CD (bước 6.3)**
- Pipeline báo lỗi, app production vẫn chạy phiên bản cũ.
- Developer kiểm tra log deploy hoặc deploy lại commit đã ổn định trước đó.

**C. Cần rollback sau khi deploy**
- Chạy lại workflow với commit SHA cũ, hoặc chọn bản deploy cũ trên nền tảng hosting.
- App quay về phiên bản trước trong vài phút.

## Hậu điều kiện
- Code trên `main` luôn đã qua test.
- Mỗi phiên bản deploy có thể truy vết về một commit và một image cụ thể.
- Lịch sử build và deploy hiển thị trong tab Actions.

## Tiêu chí nghiệm thu
- [ ] PR có lỗi test bị chặn không cho merge.
- [ ] PR đã pass CI được merge thành công.
- [ ] Sau khi merge, app tự động được deploy và `GET /health` trả về `ok`.
- [ ] Thực hiện được rollback về một commit cũ.
- [ ] Không có secret nào xuất hiện trong code hoặc log.

## Kịch bản trình diễn (khoảng 5 phút)
1. Push một commit làm test fail. Chỉ cho thấy PR bị đỏ và không merge được.
2. Sửa lỗi, push lại. CI xanh.
3. Merge PR. Mở tab Actions để xem job CD chạy.
4. Mở URL app, gọi `/health` để chứng minh bản mới đã lên.
5. Rollback về commit trước và kiểm tra lại.

## Cấu trúc thư mục gợi ý
```
cicd-demo/
├── app.py
├── test_app.py
├── requirements.txt
├── Dockerfile
└── .github/
    └── workflows/
        └── ci-cd.yml
```
