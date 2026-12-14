# Pathwise - AI Personalized Learning Platform

Ứng dụng học tập cá nhân hóa gồm:
- Frontend React + Vite.
- Backend REST API bằng Flask.
- SQLite mặc định.
- Mô hình dự đoán kết quả học tập bằng scikit-learn.
- AI Tutor và tạo lộ trình bằng Groq API.

## Yêu cầu

- Windows 10/11.
- Python 3.9 trở lên.
- Node.js 20.19+ hoặc 22.12+, kèm npm.
- Git không bắt buộc nếu đã có sẵn thư mục project.
- Groq API key chỉ cần để dùng AI Tutor và tạo lộ trình học bằng AI.

Mở PowerShell tại thư mục `ai_tutor` hoặc thư mục gốc chứa `backend` và `frontend`.

## 1. Cài đặt và chạy backend

Mở terminal PowerShell thứ nhất:

```powershell
cd E:\chuyende2\ai_tutor\backend

py -m venv .venv
.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Nếu PowerShell chặn kích hoạt môi trường ảo:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Khởi tạo SQLite và dữ liệu mẫu:

```powershell
python seed.py
```

Chạy backend:

```powershell
python run.py
```

Backend mặc định chạy tại:

- API: `http://localhost:5000`
- Health check: `http://localhost:5000/api/health`

Giữ terminal backend luôn mở.

> Chỉ seed lại database khi cần reset dữ liệu khóa học mẫu. `python seed.py` tạo lại Subject, Lesson, Quiz và QuizQuestion.

## 2. Cài đặt và chạy frontend

Mở terminal PowerShell thứ hai:

```powershell
cd E:\chuyende2\ai_tutor\frontend
npm install
npm run dev
```

Mở URL do Vite hiển thị, mặc định:

- `http://localhost:3000`

Vite proxy các request `/api` tới backend `http://localhost:5000`.

## 3. Sử dụng ứng dụng

1. Mở `http://localhost:3000`.
2. Đăng ký tài khoản mới.
3. Nhập hồ sơ học tập.
4. Làm bài đánh giá.
5. Tạo lộ trình học.
6. Học bài, làm quiz và xem Dashboard để theo dõi chuỗi ngày học liên tiếp.

Project không cấu hình tài khoản mặc định.

## Cấu hình biến môi trường

Tạo `backend/.env` nếu cần tùy chỉnh:

```dotenv
JWT_SECRET_KEY=replace-with-a-long-random-secret
DATABASE_URL=sqlite:///dev.db
GROQ_API_KEY=
GROQ_MODEL=llama-3.3-70b-versatile
```

- `JWT_SECRET_KEY`: khóa ký JWT. Bắt buộc thay đổi trước khi triển khai production.
- `DATABASE_URL`: mặc định là SQLite. Có thể dùng PostgreSQL bằng cách đặt URL kết nối phù hợp.
- `GROQ_API_KEY`: bắt buộc để sử dụng AI Tutor và tạo lộ trình bằng Groq.
- `GROQ_MODEL`: model Groq mặc định là `llama-3.3-70b-versatile`.

Frontend mặc định gọi `http://localhost:5000/api`. Nếu backend chạy ở URL khác, tạo `frontend/.env.local`:

```dotenv
VITE_API_BASE_URL=http://localhost:5000/api
```

Sau đó khởi động lại `npm run dev`.

## Lệnh chạy nhanh

Terminal backend:

```powershell
cd E:\chuyende2\ai_tutor\backend
.\.venv\Scripts\Activate.ps1
python run.py
```

Terminal frontend:

```powershell
cd E:\chuyende2\ai_tutor\frontend
npm run dev
```

## Build frontend

```powershell
cd E:\chuyende2\ai_tutor\frontend
npm run build
npm run preview
```

## Huấn luyện lại mô hình dự đoán

Từ thư mục backend:

```powershell
python -m app.ml.train_model
```

Script đọc `E:\chuyende2\ai_tutor\data\AI_Personalized_Learning.csv` và lưu mô hình tại `backend/ml_models/performance_predictor.pkl` cùng `ml_models/performance_predictor.pkl`.

## API chính

| Nhóm | Endpoint |
| --- | --- |
| Health | `GET /api/health` |
| Xác thực | `POST /api/auth/register`, `POST /api/auth/login`, `GET /api/auth/me` |
| Hồ sơ | `PUT /api/profile/update` |
| Đánh giá | `GET /api/assessment/subjects`, `POST /api/assessment/submit` |
| Lộ trình | `POST /api/learning-path/generate`, `GET /api/learning-path/` |
| Bài học | `/api/lessons/...` |
| Dashboard | `/api/dashboard/stats` (bao gồm chuỗi học tập hiện tại và tốt nhất), `/api/dashboard/weekly-progress` |
| Gợi ý | `GET /api/recommendations/` |
| AI Tutor | `POST /api/chat/message`, `GET /api/chat/history` |

Ngoại trừ đăng ký, đăng nhập và health check, các endpoint yêu cầu JWT.

## Cấu trúc thư mục

```text
ai_tutor/
├── backend/
│   ├── app/
│   │   ├── models/
│   │   ├── routes/
│   │   ├── services/
│   │   ├── ml/
│   │   └── study_materials/
│   ├── instance/
│   ├── ml_models/
│   ├── config.py
│   ├── requirements.txt
│   ├── run.py
│   └── seed.py
├── data/
│   └── AI_Personalized_Learning.csv
├── frontend/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
└── ml_models/
    └── performance_predictor.pkl
```

## Xử lý lỗi thường gặp

### Backend không chạy hoặc thiếu package

Kiểm tra môi trường ảo đã được kích hoạt:

```powershell
cd E:\chuyende2\ai_tutor\backend
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python run.py
```

### Cổng 5000 hoặc 3000 đã được sử dụng

Đóng tiến trình đang dùng cổng đó hoặc cấu hình cổng mới. Nếu đổi cổng backend, cập nhật `VITE_API_BASE_URL` và cấu hình proxy trong `frontend/vite.config.js`.

### Frontend không gọi được API

Kiểm tra:

1. Backend đã chạy tại `http://localhost:5000`.
2. `http://localhost:5000/api/health` trả về trạng thái `ok`.
3. File `frontend/.env.local` có URL đúng, nếu đã tạo.

### AI Tutor hoặc tạo lộ trình không hoạt động

Kiểm tra `GROQ_API_KEY` trong `backend/.env`, sau đó khởi động lại backend.

## Ghi chú môi trường phát triển

Backend dùng Flask development server và CORS cho phép `/api/*` từ mọi origin. Đây là cấu hình phát triển, không nên dùng trực tiếp cho production.
