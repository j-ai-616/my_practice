import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="동작캠퍼스 근처 맛집", layout="wide")

st.title("🍽️ 동작캠퍼스 근처 맛집 정리")
st.write("서울 동작구 보라매로 87 근처 맛집 리스트")

# CSV 읽기
df = pd.read_csv("restaurants.csv", encoding="utf-8-sig")

# 결측치 처리
df = df.fillna("")

# 오늘의메뉴 랜덤 추천
import random

st.markdown(
    """
    <style>
    div.stButton > button {
        background-color: #ef4444;
        color: white;
        font-size: 20px;
        font-weight: bold;
        padding: 14px 28px;
        border-radius: 12px;
        border: none;
    }
    div.stButton > button:hover {
        background-color: #dc2626;
    }
    </style>
    """,
    unsafe_allow_html=True
)

if st.button("🍀 오늘의 점심 랜덤 추천"):
    if not df.empty:
        pick = df.sample(1).iloc[0]

        st.markdown("## 🙆🏻‍♀️🙆🏻‍♂️ 오늘의 점심 추천")

        col1, col2 = st.columns([1,2])

        with col1:
            image_path = str(pick["이미지"]).strip()
            if image_path and Path(image_path).exists():
                st.image(image_path, use_container_width=True)

        with col2:
            st.markdown(f"### {pick['식당명']}")
            st.write(f"**분류** : {pick['분류']}")
            st.write(f"**대표메뉴** : {pick['대표메뉴']}")
            st.write(f"**주소** : {pick['주소']}")

            link = str(pick["네이버지도링크"]).strip()
            if link:
                st.link_button("네이버 지도 보기", link)

        st.markdown("---")

# 사이드바 필터
st.sidebar.header("조건 선택")

category_list = ["전체"] + sorted([x for x in df["분류"].unique().tolist() if x])
selected_category = st.sidebar.selectbox("분류", category_list)

keyword = st.sidebar.text_input("식당명 / 대표메뉴 검색")

sort_option = st.sidebar.selectbox(
    "정렬 기준",
    ["기본순", "식당명 가나다순"]
)

# 필터링
filtered_df = df.copy()

if selected_category != "전체":
    filtered_df = filtered_df[filtered_df["분류"] == selected_category]

if keyword:
    filtered_df = filtered_df[
        filtered_df["식당명"].str.contains(keyword, case=False, na=False) |
        filtered_df["대표메뉴"].str.contains(keyword, case=False, na=False)
    ]

# 정렬
if sort_option == "식당명 가나다순":
    filtered_df = filtered_df.sort_values(by="식당명", ascending=True)

st.subheader(f"검색 결과: {len(filtered_df)}곳")

# 표로 보기
with st.expander("표로 보기"):
    show_df = filtered_df[["식당명", "분류", "대표메뉴", "주소"]].copy()
    st.dataframe(show_df, use_container_width=True)

# 카드 형태 출력
st.subheader("맛집 카드")

if filtered_df.empty:
    st.warning("조건에 맞는 식당이 없습니다.")
else:
    for _, row in filtered_df.iterrows():
        col1, col2 = st.columns([1, 2])

        with col1:
            image_path = str(row["이미지"]).strip()
            if image_path and Path(image_path).exists():
                st.image(image_path, use_container_width=True)
            else:
                st.info("이미지 없음")

        with col2:
            st.markdown(f"### {row['식당명']}")
            st.write(f"**분류**: {row['분류']}")
            st.write(f"**대표메뉴**: {row['대표메뉴']}")
            st.write(f"**주소**: {row['주소']}")

            link = str(row["네이버지도링크"]).strip()
            if link:
                st.link_button("네이버 지도 보기", link)

        st.divider()