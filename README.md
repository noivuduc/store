# store.noivuduc.com

Trang cửa hàng app tĩnh, song ngữ EN/VI, chạy trên GitHub Pages.

- Sửa chữ: `assets/site.js` (STR.en, STR.vi). Thêm app: mảng `APPS` trong cùng file.
- Sửa khung trang: `build.py`, rồi chạy `python3 build.py` để sinh lại các file HTML.
- Bản AppLock mới: đổi `DMG` trong `build.py` và chuỗi `ver` trong `site.js`, chạy lại `build.py`.
- Xem thử trên máy: `python3 -m http.server 8765`.
