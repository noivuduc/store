# AGENTS.md

- Nội dung giới thiệu app phải lấy từ hành vi thật trong mã app (~/AppLock/applock): giá trị mặc định, giới hạn, điều app không làm. Kiểm tra mặc định trước khi viết.
- Tránh câu sáo kiểu "Hầu hết X… còn chúng tôi thì không" và lời khen chung chung.
- Chữ nằm trong `assets/site.js` (cả EN và VI); sửa khung trong `build.py` rồi chạy `python3 build.py`.
- Bài hướng dẫn (`/guides/…` tiếng Anh, `/vi/…` tiếng Việt) chỉ có một ngôn ngữ: chữ nằm trong `build.py` (`EN_GUIDE`, `VI_GUIDE`), hai bản nối nhau bằng `hreflang`. Sửa bài thì sửa cả hai bản và đổi `LASTMOD`.
- Thông tin về app khác (giá, tính năng) phải kiểm chứng từ trang chính thức của họ; không chắc thì không ghi con số.
- `robots.txt` và `sitemap.xml` do `build.py` sinh ra; trang mới tự vào sitemap qua `page()`.
