import streamlit as st

# 1. عرض العنوان
st.title("Tip Calculator")

# 2. إدخال قيمة الفاتورة
bill = st.number_input("Enter the bill amount:", min_value=0.0, step=1.0)

# 3. إدخال نسبة البقشيش (من 0 إلى 100، والافتراضي 10)
percentage = st.slider("Select tip percentage (%):", min_value=0, max_value=100, value=10)

# 4. إضافة زر Calculate
if st.button("Calculate"):
    # 5. حساب البقشيش وإجمالي الفاتورة وعرضهم
    tip = bill * percentage / 100
    total_bill = bill + tip
    
    st.success(f"Tip amount: {tip:.2f}")
    st.info(f"Total bill: {total_bill:.2f}")