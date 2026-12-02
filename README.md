# OrderCheckApp – CI/CD demo

API ghi chú Flask (`GET /health`, `POST /notes`, `GET /notes`) với pipeline GitHub Actions.
Mô tả use case: [usecase-cicd-demo.md](usecase-cicd-demo.md).

## Chạy local

```bash
pip install -r requirements.txt
flake8 . && pytest
python app.py          # http://localhost:8000/health
docker build -t notes . && docker run -p 8000:8000 notes
```

## Pipeline (`.github/workflows/ci-cd.yml`)

| Sự kiện | Job |
|---|---|
| Pull Request vào `main` | `ci` (lint + test) |
| Push/merge vào `main` | `ci` → `build-and-push` (ghcr.io, tag = commit SHA) → `deploy` |
| Chạy tay (`workflow_dispatch`, nhập SHA) | `rollback` |

## Thiết lập một lần

1. **Render:** tạo Web Service kiểu *Existing image* trỏ tới `ghcr.io/<owner>/<repo>:<sha bất kỳ>`
   (đặt package ghcr là public, hoặc thêm registry credential trên Render).
   Health check path: `/health`. Copy **Deploy Hook URL** của service.
2. **GitHub → Settings → Secrets → Actions:** thêm `RENDER_DEPLOY_HOOK_URL`.
3. **GitHub → Settings → Environments:** tạo environment `production`
   (có thể bật required reviewer cho deploy/rollback).
4. **Branch protection cho `main`:** bật *Require status checks* và chọn job `ci`
   để PR lỗi test không merge được.

## Rollback

Actions → *CI/CD* → *Run workflow* → nhập commit SHA 40 ký tự cũ. Image của SHA đó đã có sẵn
trên ghcr.io nên app quay về phiên bản trước sau vài phút.
