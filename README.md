# Pathwise — Nền tảng học tập cá nhân hóa

Pathwise là ứng dụng web hỗ trợ người học xây dựng lộ trình học phù hợp với mục tiêu và trình độ. Ứng dụng kết hợp bài đánh giá kiến thức, bài học và quiz, theo dõi tiến độ, gợi ý nội dung cần học tiếp theo, dự đoán kết quả học tập và trợ giảng AI.

Repository gồm frontend React/Vite, backend REST API dùng Flask, cơ sở dữ liệu SQLite mặc định, dữ liệu khóa học mẫu và mô hình dự đoán hiệu suất học tập.

## Tính năng

- Đăng ký và đăng nhập bằng email, mật khẩu; API bảo vệ các chức năng người dùng bằng JWT.
- Khai báo hồ sơ học tập: trình độ, lĩnh vực quan tâm và mục tiêu học.
- Làm bài đánh giá theo môn học; xem điểm, trình độ ước tính, chủ đề đã vững và chủ đề cần cải thiện.
- Tạo lộ trình học cá nhân hóa bằng Groq dựa trên mục tiêu, trình độ và kết quả đánh giá.
- Học bài, làm quiz, lưu tiến độ, thời gian học và sự kiện mất tập trung.
- Xem dashboard gồm tiến độ tuần, kết quả quiz, mức độ hoàn thành theo môn và huy hiệu.
- Nhận gợi ý bài học và dự đoán nhóm kết quả học tập bằng mô hình Random Forest (có logic dự phòng nếu không nạp được mô hình).
- Trao đổi với trợ giảng AI; lịch sử hội thoại được lưu theo tài khoản. Trợ giảng có thể truy xuất tài liệu trong `backend/app/study_materials/` để bổ sung ngữ cảnh.

## Công nghệ

| Thành phần | Công nghệ |
| --- | --- |
| Frontend | React 19, Vite 8, React Router, Axios, Recharts, Tailwind CSS |
| Backend | Python, Flask, Flask-SQLAlchemy, Flask-JWT-Extended |
| Cơ sở dữ liệu | SQLite mặc định; có thể cấu hình PostgreSQL qua `DATABASE_URL` |
| AI | Groq API cho trợ giảng và tạo lộ trình; TF-IDF để tìm tài liệu liên quan |
| Dự đoán | scikit-learn Random Forest |

## Yêu cầu

- Python 3.9 trở lên và `pip`.
- Node.js đáp ứng yêu cầu của Vite 8 (Node.js 20.19+ hoặc 22.12+), kèm npm.
- Khóa API Groq chỉ cần nếu muốn sử dụng trợ giảng AI và tạo lộ trình.

## Chạy ứng dụng cục bộ

Mở hai terminal riêng: một cho backend và một cho frontend.

### 1. Cài đặt và khởi chạy backend

Trong PowerShell:

```powershell
cd E:\chuyende2\ai_tutor\backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Nếu PowerShell chặn kích hoạt môi trường ảo, cho phép script trong terminal hiện tại rồi kích hoạt lại:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Khởi tạo các bảng và nội dung khóa học mẫu:

```powershell
python seed.py
```

Sau đó chạy API:

```powershell
python run.py
```

Backend chạy tại `http://localhost:5000`. Có thể kiểm tra trạng thái API tại `http://localhost:5000/api/health`.

> **Lưu ý:** Chỉ cần chạy `python seed.py` khi khởi tạo dữ liệu mẫu lần đầu. Script xóa và tạo lại danh mục môn học, bài học, quiz và câu hỏi; chạy lại có thể ảnh hưởng tiến độ học gắn với nội dung đó.

### 2. Cài đặt và khởi chạy frontend

Trong terminal PowerShell thứ hai:

```powershell
cd E:\chuyende2\ai_tutor\frontend
npm install
npm run dev
```

Mở địa chỉ Vite hiển thị trong terminal, mặc định là `http://localhost:3000`. Cấu hình Vite chuyển tiếp các request `/api` tới backend tại `http://localhost:5000`.

### 3. Bắt đầu sử dụng

1. Tạo tài khoản tại trang đăng ký; nhập trình độ, lĩnh vực quan tâm và mục tiêu học.
2. Làm bài đánh giá để ghi nhận trình độ và các chủ đề cần tập trung.
3. Tạo lộ trình học, sau đó học bài và làm quiz.
4. Theo dõi kết quả trên Dashboard hoặc đặt câu hỏi cho AI Tutor.

Không có tài khoản mẫu được cấu hình sẵn; hãy đăng ký tài khoản trong ứng dụng.

## Cấu hình

Backend đọc các biến môi trường qua `python-dotenv`. Có thể tạo file `backend/.env`:

```dotenv
JWT_SECRET_KEY=replace-with-a-long-random-secret
DATABASE_URL=sqlite:///dev.db
GROQ_API_KEY=
GROQ_MODEL=llama-3.3-70b-versatile
```

- `JWT_SECRET_KEY`: khóa ký JWT. Giá trị mặc định trong cấu hình phục vụ phát triển, không dùng mặc định này khi triển khai thật.
- `DATABASE_URL`: mặc định dùng SQLite; có thể đổi sang URL PostgreSQL nếu đã chuẩn bị cơ sở dữ liệu.
- `GROQ_API_KEY`: khóa Groq cần thiết để gọi AI. Nếu chưa cấu hình, các tính năng cần Groq (chat và tạo lộ trình) sẽ không hoạt động.
- `GROQ_MODEL`: tên model Groq; mặc định là `llama-3.3-70b-versatile`.

Frontend mặc định gọi API tại `http://localhost:5000/api`. Nếu backend chạy ở địa chỉ khác, tạo `frontend/.env.local` và đặt:

```dotenv
VITE_API_BASE_URL=http://localhost:5000/api
```

Thay URL bằng địa chỉ API thực tế nếu khác cấu hình mặc định.

## API chính

Các endpoint nghiệp vụ (ngoại trừ health check) yêu cầu JWT, trừ đăng ký và đăng nhập.

| Nhóm | Một số endpoint |
| --- | --- |
| Trạng thái | `GET /api/health` |
| Tài khoản | `POST /api/auth/register`, `POST /api/auth/login`, `GET /api/auth/me` |
| Hồ sơ | `PUT /api/profile/update` |
| Đánh giá | `GET /api/assessment/subjects`, `GET /api/assessment/start/<subject_id>`, `POST /api/assessment/submit`, `GET /api/assessment/results` |
| Lộ trình | `POST /api/learning-path/generate`, `GET /api/learning-path/`, `POST /api/learning-path/regenerate` |
| Bài học và quiz | `/api/lessons/...` |
| Dashboard | `/api/dashboard/stats`, `/api/dashboard/weekly-progress`, `/api/dashboard/quiz-performance`, `/api/dashboard/topic-mastery`, `/api/dashboard/achievements` |
| Gợi ý và dự đoán | `GET /api/recommendations/`, `GET /api/recommendations/performance` |
| AI Tutor | `POST /api/chat/message`, `GET /api/chat/history`, `DELETE /api/chat/clear` |

Frontend tự đính kèm JWT từ `localStorage` vào request API. Khi API trả về `401`, ứng dụng xóa phiên đăng nhập phía trình duyệt và chuyển người dùng về trang đăng nhập.

## Dữ liệu học tập và mô hình

- `backend/seed.py` cung cấp nội dung mẫu cho Python, Data Science và Web Development, gồm bài học, quiz và câu hỏi. Dữ liệu này được ghi vào cơ sở dữ liệu khi chạy lệnh seed.
- `backend/app/study_materials/` chứa các tài liệu văn bản mà dịch vụ tìm kiếm TF-IDF dùng để lấy ngữ cảnh cho AI Tutor.
- `data/AI_Personalized_Learning.csv` là dữ liệu đầu vào của script huấn luyện mô hình. Mô hình Random Forest đã được lưu tại `ml_models/performance_predictor.pkl`; bản sao cũng có trong `backend/ml_models/`.
- Huấn luyện lại mô hình là tùy chọn. Từ thư mục `backend`, chạy:

  ```powershell
  python -m app.ml.train_model
  ```

  Script đọc CSV trong thư mục `data/` và ghi mô hình vào `backend/ml_models/` cùng `ml_models/`.

## Cấu trúc repository

```text
ai_tutor/
├── backend/
│   ├── app/
│   │   ├── ml/                 # Huấn luyện mô hình
│   │   ├── models/             # Mô hình dữ liệu
│   │   ├── routes/             # REST API
│   │   ├── services/           # Dịch vụ RAG
│   │   └── study_materials/    # Tài liệu học cho AI Tutor
│   ├── config.py
│   ├── requirements.txt
│   ├── run.py
│   └── seed.py
├── data/
│   └── AI_Personalized_Learning.csv
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── context/
│   │   ├── pages/
│   │   └── services/
│   ├── package.json
│   └── vite.config.js
└── ml_models/
    └── performance_predictor.pkl
```

## Kiểm tra frontend

Từ thư mục `frontend`, chạy lệnh build để kiểm tra ứng dụng:

```powershell
npm run build
```

## Lưu ý triển khai

Backend hiện khởi chạy bằng Flask development server (`debug=True`) và cấu hình CORS cho phép mọi origin trên `/api/*`; đây là thiết lập phát triển, cần được rà soát và thay đổi trước khi đưa lên môi trường production. Hãy cấu hình khóa JWT riêng, cơ sở dữ liệu phù hợp và khóa Groq an toàn; không commit file `.env` hoặc bí mật vào repository.
