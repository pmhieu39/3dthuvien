# Forma3D trên Cloudflare Pages

Dữ liệu của bản f0013858 nằm trong [GitHub Releases](https://github.com/pmhieu39/3dthuvien/releases/tag/forma-assets-f0013858). Giữ nguyên tag và tên từng tệp. 98 khối .bin chứa 39.170 tệp. index.json ánh xạ đường dẫn thành số khối, vị trí bắt đầu, số byte lưu và số byte gốc. JS, HTML và TXT được nén gzip riêng. Hai tệp bổ sung là bộ tạo cây PolyPlant và GLB của chân nến B07B8JXP8G.

Chạy từ thư mục gốc repo với Python 3. Mỗi lần dựng dùng thư mục đích riêng nằm cạnh thư mục repo. Chỉ triển khai thư mục release-site. Bản nguồn cũ và dữ liệu trong Git dùng để phục hồi.

    python deploy-release/build.py
    npx wrangler pages deploy ../release-site --project-name 3dthuvien --branch release-preview
    python -X utf8 deploy-release/check.py https://release-preview.3dthuvien.pages.dev 98
    npx wrangler pages deploy ../release-site --project-name 3dthuvien --branch main

check.py cần requests và bản Git có commit f0013858. Script tải mẫu theo từng khối, nhóm và định dạng rồi so mã Git. Lệnh triển khai main chỉ dùng sau khi kiểm tra trang xem trước. Có thể hoàn tác trong Cloudflare Pages bằng cách khôi phục bản production trước đó.

Worker tra cứu 128 bảng nhỏ, lấy đúng dải byte từ Releases và lưu đệm phản hồi. Các yêu cầu này tính vào hạn mức Workers. Các liên kết ngoài của Amazon ABO và máy bay vẫn lấy từ nguồn bên ngoài. Mô hình tự sinh được tạo trong trình duyệt.

Khi thêm dữ liệu cần tạo phiên bản Releases mới và cập nhật mã phiên bản, mã kiểm tra index, tên tệp giao diện và khóa cache. Không ghi đè khối cũ. Các lệnh trên dựng lại bản đã phát hành, không tự nhập tệp mới.
