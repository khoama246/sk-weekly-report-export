**Project Status Report [2026-07-24]**

**1. Overview:**
* **1.2 Dự án: Booking**
  * **Công việc đang làm:**
    * Tạm thời giảm task enhance tập trung chuyển hướng cải thiện Booking SQL để chuẩn bị release.
    * Điều tra hoạt động và traffic của batch auto_block chạy theo schedule mỗi 5 phút.
    * Fix bug UI site user với waiting booking.
  * **Plan tiếp theo:**
    * Fix các bug liên kết của FPT khi call bach auto_block của booking firestore
    * Chuẩn bị tài liệu để tham gia meet với bên FPT về relase SQL Booking
    * Test và fix bug UI booking site user cho feature booking waiting
  * **Nhân sự:** KhoaMA, HoangNM
  * **Tiến độ tổng thể:** Đúng kế hoạch

* **1.3 Dự án: Workcard**
  * **Công việc đang làm:**
    * Disable feature edit manual file đối với task brand
    * Triển khai feature revert multiple tasks status
  * **Plan tiếp theo:**
    * Tiếp tục chờ thêm requests mới
  * **Nhân sự:** KhoaMA, AnVV 
  * **Tiến độ tổng thể:** Đúng kế hoạch

* **1.4 Dự án: Buddycom**
  * **Công việc đang làm:**
    * Hiện pending lại bởi khách đang focus vào soluion cho DMB
  * **Plan tiếp theo:**
    * Hiện vẫn chờ thêm requests
  * **Nhân sự:** KhoaMA
  * **Tiến độ tổng thể:** Đúng kế hoạch

* **1.5 Dự án: Máy Sub - Web**
  * **Công việc đang làm:**
    * Sửa lại layout màn hình main và màn hình show table
    * Cải thiện xử lý các exception case trong luồng xử lý booking
    * Triển khai các solution để bảo đảm security cho hệ thống gồm Armor và Secret key
  * **Plan tiếp theo:**
    * Tiếp tục Triển khai security và Fix API cho đồng bộ với status API phía FPT
  * **Nhân sự:** KhoaMA
  * **Tiến độ tổng thể:** Đúng kế hoạch



**2. Có vấn đề gì không?**

* **Issue 1:** Hiện các task phía Yoyaku đang down priority xuống để dành effort cho máy Sub và DMB. Nên hiện effort anh HoangNM3 vẫn handle ổn. Nhưng nếu khách hàng muốn đẩy nhanh máy Sub và DMB thì and HoangNM3 có khả năng bị overload vì 2 account KhoaMA và AnhDN5 hiện đang bị kéo effort sang DMB và Workcard
  * **Risk:** Low
  * **Action:** KhoaMA sẽ giành thời gian tìm hiểu lại hệ thống của máy Sub và support cho anh HoangNM3 nếu cần.



**3. Nhân sự có overload không?**

- NONE


**4. Other:**

- NONE
