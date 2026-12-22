# FaceRecognition

Hệ thống nhận diện khuôn mặt và điểm danh.

## Cấu trúc thư mục

```text
FaceRecognition/
├── README.md
├── requirements.txt
├── data/               # Dữ liệu (không commit, có script tải)
├── notebooks/          # 01_eda.ipynb, 02_train.ipynb
├── src/                # Mã nguồn chính (data.py, model.py, train.py, evaluate.py, database.py)
├── results/            # Bảng số liệu, hình vẽ kết quả
├── report/             # Báo cáo, slide, biên bản họp
└── demo/               # app.py (Streamlit / Gradio)
```

## Cài đặt

1. Tạo và kích hoạt môi trường ảo (Python 3.12):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Cài đặt thư viện:
   ```powershell
   pip install -r requirements.txt
   pip install --no-deps face_recognition
   ```

## Tải dữ liệu

*(Ghi hướng dẫn hoặc chạy script tải dữ liệu trong thư mục `data/`)*

## Cách chạy

- Huấn luyện: `python src/train.py`
- Đánh giá: `python src/evaluate.py`
- Chạy demo: `streamlit run demo/app.py` (hoặc `python demo/app.py`)

## Kết quả chính

*(Cập nhật bảng số liệu và kết quả đánh giá mô hình tại đây)*
