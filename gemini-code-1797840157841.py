import streamlit as st
from pypdf import PdfReader

st.set_page_config(page_title="PDF 印製計費計算機", page_icon="📄")

st.title("📄 PDF 檔案計費計算機")
st.write("上傳一個或多個 PDF，自動計算總頁數與預估金額。")

col1, col2, col3 = st.columns(3)
price_per_page = col1.number_input("每頁單價 (元)", min_value=0.0, value=1.5, step=0.5)
base_fee = col2.number_input("基本處理費 (元)", min_value=0.0, value=0.0, step=5.0)
discount_pct = col3.number_input("折扣 (%)", min_value=0.0, max_value=100.0, value=0.0, step=5.0)

uploaded_files = st.file_uploader("選擇 PDF 檔案", type=["pdf"], accept_multiple_files=True)

if uploaded_files:
    rows = []
    total_pages = 0

    for f in uploaded_files:
        try:
            reader = PdfReader(f)
            pages = len(reader.pages)
        except Exception as e:
            pages = 0
            st.warning(f"無法讀取 {f.name}：{e}")

        subtotal = pages * price_per_page
        total_pages += pages
        rows.append({"檔案名稱": f.name, "頁數": pages, "小計 (元)": round(subtotal, 2)})

    st.subheader("明細表")
    st.dataframe(rows, use_container_width=True)

    raw_total = total_pages * price_per_page + base_fee
    final_total = raw_total * (1 - discount_pct / 100)

    m1, m2, m3 = st.columns(3)
    m1.metric("總頁數", f"{total_pages} 頁")
    m2.metric("折扣前金額", f"{raw_total:,.2f} 元")
    m3.metric("應付金額", f"{final_total:,.2f} 元")
