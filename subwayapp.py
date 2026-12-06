
import datetime
import os
import dotenv
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import requests
import streamlit as st

dotenv.load_dotenv()
인증키 = st.secrets["seoulkey"]

plt.rcParams["font.family"] = "NanumGothic"
plt.rcParams["axes.unicode_minus"] = False

st.set_page_config(page_title="서울 지하철 승하차 인원 분석", layout="wide")

st.markdown(
    """
    <style>
    .block-container {
        padding-top: 1.5rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    selected_date = st.date_input("사용일자 선택", value=datetime.date.today())

st.markdown(
    "<h1 style='text-align: center;'>서울 지하철 승하차 인원 분석</h1>",
    unsafe_allow_html=True,
)

with st.expander("프로젝트 설명서 보기(클릭해 보세요)"):
    st.write("서울 열린데이터광장 API를 활용하여 선택한 일자의 지하철 역별 승하차 인원 데이터를 조회하고 분석합니다.")
    st.write("데이터의 기본 정보와 총승객수 통계 요약 및 상위 3개 역을 확인하실 수 있습니다.")
    st.write("역명(호선명) 기준 총승객수 및 승하차 승객수 상위 10개 항목을 복합 차트로 시각화합니다.")

st.divider()

use_ymd = selected_date.strftime("%Y%m%d")
url = f"http://openapi.seoul.go.kr:8088/{인증키}/json/CardSubwayStatsNew/1/1000/{use_ymd}"
response = requests.get(url)
data = response.json()

if (
    "CardSubwayStatsNew" not in data
    or "row" not in data["CardSubwayStatsNew"]
    or len(data["CardSubwayStatsNew"]["row"]) == 0
):
    st.warning("해당 사용일자의 데이터가 없습니다. 다른 날짜를 선택해주세요.")
    st.stop()

rows = data["CardSubwayStatsNew"]["row"]
df = pd.DataFrame(rows)
df["GTON_TNOPE"] = pd.to_numeric(df["GTON_TNOPE"], errors="coerce")
df["GTOFF_TNOPE"] = pd.to_numeric(df["GTOFF_TNOPE"], errors="coerce")

st.subheader("[데이터 기본 정보]")
st.write(f"총 수집된 역/노선 수: {len(df):,} 개")
st.write(f"결측치 : {df.isnull().sum().sum():,} 개")
st.write(f"중복 행 : {df.duplicated().sum():,} 개")

df["총승객수"] = df["GTON_TNOPE"] + df["GTOFF_TNOPE"]

st.subheader("[총승객수 통계 요약]")
st.write(f"최대 총승객수: {df['총승객수'].max():,.0f} 명")
st.write(f"최소 총승객수: {df['총승객수'].min():,.0f} 명")
st.write(f"평균 총승객수: {df['총승객수'].mean():,.0f} 명")

top3 = df.groupby("SBWY_STNS_NM")["총승객수"].sum().sort_values(ascending=False).head(3)
st.subheader("[역명별 총승객수 상위 3개 역]")
for rank, (station, total) in enumerate(top3.items(), start=1):
    st.write(f"{rank}위. {station} : {total:,.0f}명")

df["역명(호선명)"] = df["SBWY_STNS_NM"] + "(" + df["SBWY_ROUT_LN_NM"] + ")"
grouped = df.groupby("역명(호선명)", as_index=False)[
    ["GTON_TNOPE", "GTOFF_TNOPE", "총승객수"]
].sum()
top10 = grouped.sort_values(by="총승객수", ascending=False).head(10)

fig, ax1 = plt.subplots(figsize=(14, 7))

x = np.arange(len(top10))
bars = ax1.bar(x, top10["총승객수"], width=0.8, color="skyblue", label="총승객수")
ax1.set_ylabel("총승객수")
ax1.yaxis.grid(True)

ax2 = ax1.twinx()
line1 = ax2.plot(
    x, top10["GTON_TNOPE"], marker="o", color="darkorange", label="승차총승객수"
)
line2 = ax2.plot(
    x, top10["GTOFF_TNOPE"], marker="s", color="blue", label="하차총승객수"
)
ax2.set_ylabel("승하차 승객수")
ax2.set_yticks(np.arange(0, 140001, 20000))
ax2.set_ylim(0, 140000)

ax1.set_xticks(x)
ax1.set_xticklabels(top10["역명(호선명)"], rotation=45, ha="right")

handles1, labels1 = ax1.get_legend_handles_labels()
handles2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(handles1 + handles2, labels1 + labels2, loc="upper right")

formatted_date = f"{use_ymd[:4]}년 {use_ymd[4:6]}월 {use_ymd[6:8]}일"
plt.title(f"[{formatted_date}] 지하철 역명(호선명) 기준 승하차 인원 상위 10개 항목")

plt.tight_layout()
st.pyplot(fig)

