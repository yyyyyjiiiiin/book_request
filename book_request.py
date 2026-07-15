import streamlit as st
import pandas as pd

st.set_page_config(page_title="마이페이지")

st.set_page_config(layout="wide")

c1, c2, c3, c4, c5, c6, c7= st.columns([4, 1, 1, 1, 3, 1, 1])
with c1:
    if st.button("인화여자고등학교 도서관"):
        st.info("홈으로이동")

with c2:
    if st.button("전자책"):
        st.info("전자책으로이동")

with c3:
    if st.button("게시판"):
        st.info("게시판으로이동")

with c4:
    if st.button("공지사항"):
        st.info("공지사항으로이동")

with c5:
    keyword = st.text_input(
    "검색",
    placeholder="검색어를 입력하세요."
)

with c6:
    if st.button("❤찜", type="tertiary"):
        st.info("찜이동")

with c7:
    if st.button("🙍‍♂️프로필", type="tertiary"):
        st.info("프로필이동")


st.divider()

st.sidebar.title("MENU")

if st.sidebar.button("반납일 조회", type="tertiary"):
    st.info("반납일 조회로이동")

if st.sidebar.button("찜 목록", type="tertiary"):
    st.info("찜 목록으로이동")

if st.sidebar.button("대출이력", type="tertiary"):
    st.info("대출이력으로이동")

if st.sidebar.button("희망도서 신청", type="tertiary"):
    st.info("희망도서 신청으로이동")

co1, co2, co3, co4, co5, co6 = st.columns([3, 2, 1, 3, 3, 1])

with co1:
    if st.button("👨‍💼프로필", type="primary"):
        st.info("프로필로이동")

with co2:
    st.write("홍길동")
    st.write("n학년n반")

with co3:
    if st.button("✏수정", type="primary"):
        st.info("수정으로이동")

with co4:
    if st.button("반납일까지?(D-day)"):
        st.info("반납일까지로이동")

with co5:
    if st.button("희망도서 신청1"):
        st.info("희망도서 신청으로이동")

st.write("희망도서 신청")
st.text_input("신청할 도서", placeholder="제목-저자-출판사")
st.text_input("신청 사유", placeholder="신청사유를 입력하세요.")

if st.button("희망도서 신청2", use_container_width=True):
    st.success("희망도서 신청 완료")
