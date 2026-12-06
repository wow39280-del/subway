# 🚇 서울 지하철 승하차 인원 분석 웹 애플리케이션

서울 열린데이터광장 Open API(`CardSubwayStatsNew`)를 활용하여, 사용자가 선택한 날짜의 서울 지하철 역별·호선별 승하차 인원 데이터를 조회하고 시각화하는 **Streamlit** 기반 웹 대시보드입니다.

---

## ✨ 주요 기능

1. **날짜별 데이터 조회**
   - 사이드바의 달력 위젯을 통해 원하는 사용일자를 직관적으로 선택할 수 있습니다.
   - 선택한 날짜의 데이터가 존재하지 않을 경우 안내 메시지를 출력합니다.

2. **데이터 기본 정보 및 통계 요약**
   - 수집된 총 역/노선 수, 결측치 및 중복 행 개수를 확인합니다.
   - 해당 일자의 최대, 최소, 평균 총승객수(승차 + 하차) 통계를 제공합니다.
   - 역명 기준 총승객수 상위 3개 역의 순위와 이용객 수를 출력합니다.

3. **상위 10개 역/호선 복합 차트 시각화**
   - `역명(호선명)` 기준으로 총승객수 상위 10개 항목을 추출합니다.
   - **막대 그래프(Bar Chart)**: 총승객수
   - **이중 축 꺾은선 그래프(Line Chart)**: 승차총승객수 및 하차총승객수 비교

---

## 🛠️ 기술 스택

- **Language**: Python 3.8+
- **Web Framework**: Streamlit
- **Data Analysis**: Pandas, NumPy
- **Visualization**: Matplotlib
- **API & Environment**: Requests, python-dotenv

---

## 🚀 설치 및 실행 방법

### 1. 저장소 클론 (Clone)
```bash
git clone https://github.com/your-username/your-repository-name.git
cd your-repository-name
```

### 2. 필수 패키지 설치
```bash
pip install streamlit pandas numpy matplotlib requests python-dotenv
```

### 3. API 인증키 설정 (Streamlit Secrets)
이 프로젝트는 `st.secrets`를 통해 서울 열린데이터광장 인증키를 불러옵니다. 프로젝트 루트 경로에 `.streamlit` 폴더를 만들고 `secrets.toml` 파일을 생성하여 인증키를 입력하세요.

**`.streamlit/secrets.toml`**
```toml
seoulkey = "발급받은_서울열린데이터광장_인증키"
```

### 4. 애플리케이션 실행
```bash
streamlit run subwayapp.py
```

---

## 📂 파일 구조

```text
├── .streamlit/
│   └── secrets.toml     # API 인증키 설정 파일 (GitHub 업로드 시 .gitignore에 추가 권장)
├── subwayapp.py         # 메인 Streamlit 웹 애플리케이션 소스 코드
└── README.md            # 프로젝트 설명서
```

---

## 📌 주의사항
- 그래프의 한글 깨짐 방지를 위해 `NanumGothic` 폰트가 시스템 또는 배포 환경(예: Streamlit Community Cloud의 `packages.txt`에 `fonts-nanum` 추가)에 설치되어 있어야 합니다.
- 보안상 API 인증키가 포함된 `.streamlit/secrets.toml` 파일은 `.gitignore`에 등록하여 GitHub에 노출되지 않도록 주의하세요.