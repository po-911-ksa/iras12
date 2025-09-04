import streamlit as st
import pandas as pd
import numpy as np
from io import StringIO

# =========================
# إعداد عام للصفحة
# =========================
st.set_page_config(page_title="Iris — مستكشف البيانات المتكامل", layout="wide")

# =========================
# البيانات (كلها داخل الكود)
# =========================
csv_data = """sepal_length,sepal_width,petal_length,petal_width,species
5.1,3.5,1.4,0.2,Iris-setosa
4.9,3,1.4,0.2,Iris-setosa
4.7,3.2,1.3,0.2,Iris-setosa
4.6,3.1,1.5,0.2,Iris-setosa
5,3.6,1.4,0.2,Iris-setosa
5.4,3.9,1.7,0.4,Iris-setosa
4.6,3.4,1.4,0.3,Iris-setosa
5,3.4,1.5,0.2,Iris-setosa
4.4,2.9,1.4,0.2,Iris-setosa
4.9,3.1,1.5,0.1,Iris-setosa
5.4,3.7,1.5,0.2,Iris-setosa
4.8,3.4,1.6,0.2,Iris-setosa
4.8,3,1.4,0.1,Iris-setosa
4.3,3,1.1,0.1,Iris-setosa
5.8,4,1.2,0.2,Iris-setosa
5.7,4.4,1.5,0.4,Iris-setosa
5.4,3.9,1.3,0.4,Iris-setosa
5.1,3.5,1.4,0.3,Iris-setosa
5.7,3.8,1.7,0.3,Iris-setosa
5.1,3.8,1.5,0.3,Iris-setosa
5.4,3.4,1.7,0.2,Iris-setosa
5.1,3.7,1.5,0.4,Iris-setosa
4.6,3.6,1,0.2,Iris-setosa
5.1,3.3,1.7,0.5,Iris-setosa
4.8,3.4,1.9,0.2,Iris-setosa
5,3,1.6,0.2,Iris-setosa
5,3.4,1.6,0.4,Iris-setosa
5.2,3.5,1.5,0.2,Iris-setosa
5.2,3.4,1.4,0.2,Iris-setosa
4.7,3.2,1.6,0.2,Iris-setosa
4.8,3.1,1.6,0.2,Iris-setosa
5.4,3.4,1.5,0.4,Iris-setosa
5.2,4.1,1.5,0.1,Iris-setosa
5.5,4.2,1.4,0.2,Iris-setosa
4.9,3.1,1.5,0.1,Iris-setosa
5,3.2,1.2,0.2,Iris-setosa
5.5,3.5,1.3,0.2,Iris-setosa
4.9,3.1,1.5,0.1,Iris-setosa
4.4,3,1.3,0.2,Iris-setosa
5.1,3.4,1.5,0.2,Iris-setosa
5,3.5,1.3,0.3,Iris-setosa
4.5,2.3,1.3,0.3,Iris-setosa
4.4,3.2,1.3,0.2,Iris-setosa
5,3.5,1.6,0.6,Iris-setosa
5.1,3.8,1.9,0.4,Iris-setosa
4.8,3,1.4,0.3,Iris-setosa
5.1,3.8,1.6,0.2,Iris-setosa
4.6,3.2,1.4,0.2,Iris-setosa
5.3,3.7,1.5,0.2,Iris-setosa
5,3.3,1.4,0.2,Iris-setosa
7,3.2,4.7,1.4,Iris-versicolor
6.4,3.2,4.5,1.5,Iris-versicolor
6.9,3.1,4.9,1.5,Iris-versicolor
5.5,2.3,4,1.3,Iris-versicolor
6.5,2.8,4.6,1.5,Iris-versicolor
5.7,2.8,4.5,1.3,Iris-versicolor
6.3,3.3,4.7,1.6,Iris-versicolor
4.9,2.4,3.3,1,Iris-versicolor
6.6,2.9,4.6,1.3,Iris-versicolor
5.2,2.7,3.9,1.4,Iris-versicolor
5,2,3.5,1,Iris-versicolor
5.9,3,4.2,1.5,Iris-versicolor
6,2.2,4,1,Iris-versicolor
6.1,2.9,4.7,1.4,Iris-versicolor
5.6,2.9,3.6,1.3,Iris-versicolor
6.7,3.1,4.4,1.4,Iris-versicolor
5.6,3,4.5,1.5,Iris-versicolor
5.8,2.7,4.1,1,Iris-versicolor
6.2,2.2,4.5,1.5,Iris-versicolor
5.6,2.5,3.9,1.1,Iris-versicolor
5.9,3.2,4.8,1.8,Iris-versicolor
6.1,2.8,4,1.3,Iris-versicolor
6.3,2.5,4.9,1.5,Iris-versicolor
6.1,2.8,4.7,1.2,Iris-versicolor
6.4,2.9,4.3,1.3,Iris-versicolor
6.6,3,4.4,1.4,Iris-versicolor
6.8,2.8,4.8,1.4,Iris-versicolor
6.7,3,5,1.7,Iris-versicolor
6,2.9,4.5,1.5,Iris-versicolor
5.7,2.6,3.5,1,Iris-versicolor
5.5,2.4,3.8,1.1,Iris-versicolor
5.5,2.4,3.7,1,Iris-versicolor
5.8,2.7,3.9,1.2,Iris-versicolor
6,2.7,5.1,1.6,Iris-versicolor
5.4,3,4.5,1.5,Iris-versicolor
6,3.4,4.5,1.6,Iris-versicolor
6.7,3.1,4.7,1.5,Iris-versicolor
6.3,2.3,4.4,1.3,Iris-versicolor
5.6,3,4.1,1.3,Iris-versicolor
5.5,2.5,4,1.3,Iris-versicolor
5.5,2.6,4.4,1.2,Iris-versicolor
6.1,3,4.6,1.4,Iris-versicolor
5.8,2.6,4,1.2,Iris-versicolor
5,2.3,3.3,1,Iris-versicolor
5.6,2.7,4.2,1.3,Iris-versicolor
5.7,3,4.2,1.2,Iris-versicolor
5.7,2.9,4.2,1.3,Iris-versicolor
6.2,2.9,4.3,1.3,Iris-versicolor
5.1,2.5,3,1.1,Iris-versicolor
5.7,2.8,4.1,1.3,Iris-versicolor
6.3,3.3,6,2.5,Iris-virginica
5.8,2.7,5.1,1.9,Iris-virginica
7.1,3,5.9,2.1,Iris-virginica
6.3,2.9,5.6,1.8,Iris-virginica
6.5,3,5.8,2.2,Iris-virginica
7.6,3,6.6,2.1,Iris-virginica
4.9,2.5,4.5,1.7,Iris-virginica
7.3,2.9,6.3,1.8,Iris-virginica
6.7,2.5,5.8,1.8,Iris-virginica
7.2,3.6,6.1,2.5,Iris-virginica
6.5,3.2,5.1,2,Iris-virginica
6.4,2.7,5.3,1.9,Iris-virginica
6.8,3,5.5,2.1,Iris-virginica
5.7,2.5,5,2,Iris-virginica
5.8,2.8,5.1,2.4,Iris-virginica
6.4,3.2,5.3,2.3,Iris-virginica
6.5,3,5.5,1.8,Iris-virginica
7.7,3.8,6.7,2.2,Iris-virginica
7.7,2.6,6.9,2.3,Iris-virginica
6,2.2,5,1.5,Iris-virginica
6.9,3.2,5.7,2.3,Iris-virginica
5.6,2.8,4.9,2,Iris-virginica
7.7,2.8,6.7,2,Iris-virginica
6.3,2.7,4.9,1.8,Iris-virginica
6.7,3.3,5.7,2.1,Iris-virginica
7.2,3.2,6,1.8,Iris-virginica
6.2,2.8,4.8,1.8,Iris-virginica
6.1,3,4.9,1.8,Iris-virginica
6.4,2.8,5.6,2.1,Iris-virginica
7.2,3,5.8,1.6,Iris-virginica
7.4,2.8,6.1,1.9,Iris-virginica
7.9,3.8,6.4,2,Iris-virginica
6.4,2.8,5.6,2.2,Iris-virginica
6.3,2.8,5.1,1.5,Iris-virginica
6.1,2.6,5.6,1.4,Iris-virginica
7.7,3,6.1,2.3,Iris-virginica
6.3,3.4,5.6,2.4,Iris-virginica
6.4,3.1,5.5,1.8,Iris-virginica
6,3,4.8,1.8,Iris-virginica
6.9,3.1,5.4,2.1,Iris-virginica
6.7,3.1,5.6,2.4,Iris-virginica
6.9,3.1,5.1,2.3,Iris-virginica
5.8,2.7,5.1,1.9,Iris-virginica
6.8,3.2,5.9,2.3,Iris-virginica
6.7,3.3,5.7,2.5,Iris-virginica
6.7,3,5.2,2.3,Iris-virginica
6.3,2.5,5,1.9,Iris-virginica
6.5,3,5.2,2,Iris-virginica
6.2,3.4,5.4,2.3,Iris-virginica
5.9,3,5.1,1.8,Iris-virginica
"""

df = pd.read_csv(StringIO(csv_data))
numeric_cols = ["sepal_length", "sepal_width", "petal_length", "petal_width"]
species_list = sorted(df["species"].unique())

st.title("🌸 Iris — مستكشف البيانات المتكامل (ملف واحد فقط)")

# =========================
# تبويبات الواجهة
# =========================
tab_overview, tab_explore, tab_knn, tab_about = st.tabs(
    ["نظرة عامة", "الاستكشاف والفلاتر", "تصنيف KNN + Confusion Matrix", "عن البيانات"]
)

# =========================
# تبويب: نظرة عامة
# =========================
with tab_overview:
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("عدد السجلات", len(df))
    c2.metric("عدد الأعمدة", len(df.columns))
    c3.metric("عدد الأنواع", df["species"].nunique())
    c4.metric("أكثر نوع ظهورًا", df["species"].value_counts().idxmax())

    st.subheader("البيانات الكاملة")
    st.dataframe(df, use_container_width=True)
    st.caption("🎯 الهدف: لمحة سريعة عن محتوى البيانات قبل البدء بالتحليل.")

# =========================
# تبويب: الاستكشاف والفلاتر
# =========================
with tab_explore:
    st.subheader("فلترة ذكية + بحث")
    colf1, colf2, colf3 = st.columns([2, 2, 3])

    # اختيار الأنواع
    with colf1:
        sel_species = st.multiselect("اختر الأنواع", species_list, default=species_list)

    # فلترة نطاقات رقمية
    with colf2:
        ranges = {}
        for col in numeric_cols:
            mn, mx = float(df[col].min()), float(df[col].max())
            ranges[col] = st.slider(f"المدى لـ {col}", mn, mx, (mn, mx))

    # بحث نصي عام
    with colf3:
        keyword = st.text_input("بحث نصي في جميع الأعمدة (اختياري):", "")

    # تطبيق الفلاتر
    fdf = df[df["species"].isin(sel_species)].copy()
    for col in numeric_cols:
        rmin, rmax = ranges[col]
        fdf = fdf[(fdf[col] >= rmin) & (fdf[col] <= rmax)]

    if keyword.strip():
        mask = fdf.apply(lambda r: r.astype(str).str.contains(keyword, case=False).any(), axis=1)
        fdf = fdf[mask]

    st.success(f"عدد النتائج بعد الفلترة: {len(fdf)}")
    st.dataframe(fdf, use_container_width=True)

    # --- توزيع الأنواع ---
    st.markdown("### 📊 توزيع الأنواع")
    st.bar_chart(fdf["species"].value_counts())

    # --- Scatter ---
    st.markdown("### 🧭 مخطط مبعثر (Scatter) باختيار الأعمدة")
    colx, coly = st.columns(2)
    with colx:
        x_col = st.selectbox("المحور X", numeric_cols, index=0)
    with coly:
        y_col = st.selectbox("المحور Y", numeric_cols, index=2)

    scatter_spec = {
        "mark": {"type": "point"},
        "encoding": {
            "x": {"field": x_col, "type": "quantitative"},
            "y": {"field": y_col, "type": "quantitative"},
            "color": {"field": "species", "type": "nominal"},
            "tooltip": [{"field": c} for c in df.columns],
        },
        "height": 360,
    }
    st.vega_lite_chart(fdf, scatter_spec, use_container_width=True)

# =========================
# تبويب: KNN + Confusion Matrix
# =========================
with tab_knn:
    st.subheader("🏷️ تصنيف KNN (k=3) + Confusion Matrix")

    # تحضير البيانات للتصنيف
    X = df[numeric_cols].values
    y = df["species"].values
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # تدريب KNN
    knn = KNeighborsClassifier(n_neighbors=3)
    knn.fit(X_train, y_train)

    # التنبؤ
    y_pred = knn.predict(X_test)

    # حساب Confusion Matrix
  # حساب Confusion Matrix
cm = confusion_matrix(y_test, y_pred, labels=species_list)

st.markdown("### مصفوفة True/False (Confusion Matrix)")
fig, ax = plt.subplots(figsize=(6, 4))
sns.heatmap(cm, annot=True, fmt='d', cmap='Purples', xticklabels=species_list, yticklabels=species_list)
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Confusion Matrix")
st.pyplot(fig)

    st.markdown(
        """
**شرح النتيجة بالإنجليزي:** The Confusion Matrix shows which iris species are correctly classified (diagonal) 
and which are misclassified (off-diagonal).  

**شرح بالعربي:** المصفوفة توضح الأنواع المصنفة بشكل صحيح على القطر الرئيسي، والخانات الأخرى توضح الأنواع التي تم خلطها مع غيرها.
"""
    )

# =========================
# تبويب: عن البيانات
# =========================
with tab_about:
    st.subheader("وصف الأعمدة")
    st.markdown(
        """
- **sepal_length**: طول السبلات (الورقة الخارجية للزهرة).
- **sepal_width**: عرض السبلات.
- **petal_length**: طول البتلات (الورقة الداخلية).
- **petal_width**: عرض البتلات.
- **species**: نوع الزهرة (Setosa, Versicolor, Virginica).

تم بناء هذا التطبيق ليكون **ملف واحد فقط**: البيانات + الواجهة + التحليل + الرسوم التفاعلية، بدون أي ملفات إضافية.
"""
    )
