import streamlit as st

# --- إعدادات الصفحة العامة ---
st.set_page_config(page_title="HRH Platform", layout="wide", initial_sidebar_state="collapsed")

# تخصيص المظهر (CSS) ليتناسب مع ألوان التصميم (الأخضر المائي والأبيض)
st.markdown("""
    <style>
    .main { background-color: #f9fdfd; }
    .stButton>button {
        background-color: #00a19a;
        color: white;
        border-radius: 10px;
        border: none;
        padding: 0.5rem 2rem;
        width: 100%;
    }
    .card {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        text-align: center;
        margin-bottom: 20px;
    }
    .nav-bar {
        position: fixed;
        bottom: 0;
        left: 0;
        width: 100%;
        background-color: white;
        padding: 10px;
        display: flex;
        justify-content: space-around;
        border-top: 1px solid #ddd;
        z-index: 100;
    }
    </style>
    """, unsafe_allow_html=True)

# --- إدارة التنقل بين الصفحات ---
if 'page' not in st.session_state:
    st.session_state.page = 'home'

def navigate_to(page_name):
    st.session_state.page = page_name

# --- 1. الصفحة الأولى: الرئيسية ---
if st.session_state.page == 'home':
    st.markdown("<h1 style='text-align: center; color: #1d2633;'>HRH</h1>", unsafe_allow_html=True) # الشعار العلوي
    
    st.markdown("<h2 style='text-align: center;'>نحوّل التخصص الجامعي إلى مسار وظيفي واضح يقودك لسوق العمل بثقة</h2>", unsafe_allow_html=True) # العنوان الرئيسي
    st.markdown("<p style='text-align: center; color: #666;'>منصة ذكية تربط بين الطلاب، الخريجين، والشركات... وتغلق فجوة المهارات في سوق العمل السعودي.</p>", unsafe_allow_html=True) # الوصف
    
    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("ابدأ الآن"): # زر الانتقال للصفحة الثانية
            navigate_to('identity')
    with col2:
        st.button("تعرّف على الفكرة") # نص الزر الثاني

    st.divider()
    st.markdown("<h3 style='text-align: center;'>كيف نساعدك؟</h3>", unsafe_allow_html=True) # عنوان قسم الخطوات
    
    c1, c2, c3 = st.columns(3)
    with c1: st.info("1️⃣ اختر هويتك") # نص الخطوة الأولى
    with c2: st.info("2️⃣ أدخل بياناتك") # نص الخطوة الثانية
    with c3: st.info("3️⃣ احصل على مسارك") # نص الخطوة الثالثة

# --- 2. الصفحة الثانية: اختيار الهوية ---
elif st.session_state.page == 'identity':
    st.markdown("<h2 style='text-align: center;'>اختر هويتك ليتني لك التجربة المناسبة</h2>", unsafe_allow_html=True) # عنوان الصفحة الثانية
    st.markdown("<p style='text-align: center;'>اختر الفئة التي تنتمي إليها ليتم تخصيص تجربتك داخل المنصة</p>", unsafe_allow_html=True) # نص فرعي
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("<div class='card'><h3>طالب</h3><p>اكتشف مسارك، اعرف المهارات، احصل على تدريبات</p></div>", unsafe_allow_html=True) # محتوى بطاقة الطالب
        if st.button("ابدأ كطالب"):
            navigate_to('student_form')
            
    with col2:
        st.markdown("<div class='card'><h3>خريج</h3><p>ابنِ ملفاً احترافياً، اعرف توافقك، احصل على ترشيحات</p></div>", unsafe_allow_html=True) # محتوى بطاقة خريج
        st.button("ابدأ كخريج")
        
    with col3:
        st.markdown("<div class='card'><h3>شركة</h3><p>اكتشف مواهب، حلل فجوات، وظف الكفاءات</p></div>", unsafe_allow_html=True) # محتوى بطاقة شركة
        st.button("ابدأ كشركة")

# --- 3. الصفحة الثالثة: استمارة الطالب ---
elif st.session_state.page == 'student_form':
    st.markdown("<h2 style='text-align: center;'>لنبدأ ببناء مسارك الوظيفي</h2>", unsafe_allow_html=True) # عنوان الاستمارة
    
    with st.container():
        st.selectbox("التخصص الجامعي 📚", ["علوم حاسب", "نظم معلومات", "هندسة برمجيات"]) # نص قائمة التخصص
        st.selectbox("الجامعة 🎓", ["جامعة الملك سعود", "جامعة الملك عبدالعزيز", "جامعة الأميرة نورة"]) # نص قائمة الجامعات
        st.selectbox("السنة الدراسية 🎯", ["سنة أولى", "سنة ثانية", "سنة ثالثة", "سنة رابعة", "سنة تخرج"]) # نص قائمة السنوات
        
        st.write("الاهتمامات المهنية 💡") # نص قسم الاهتمامات
        st.multiselect("", ["الأمن السيبراني", "الذكاء الاصطناعي", "تطوير الويب", "تحليل البيانات", "تجربة المستخدم"]) # خيارات الاهتمامات
        
        if st.button("عرض المسار الوظيفي 🎯"): # الزر الذي ينقل للصفحة الرابعة
            navigate_to('results')

# --- 4. الصفحة الرابعة: النتائج والمسار ---
elif st.session_state.page == 'results':
    st.markdown("<h2 style='text-align: center;'>مسارك الوظيفي في تخصصك</h2>", unsafe_allow_html=True) # عنوان صفحة النتائج
    st.markdown("<p style='text-align: center;'>هذه هي الوظائف والمهارات والتدريبات المناسبة لك بناءً على بياناتك</p>", unsafe_allow_html=True) # وصف النتائج
    
    st.subheader("الوظائف المناسبة لك 📊") # عنوان قسم الوظائف
    col1, col2 = st.columns(2)
    with col1:
        st.success("✅ محلل بيانات (92% توافق)") # اسم الوظيفة ونسبة التوافق 1
        st.success("✅ مطور واجهات (85% توافق)") # اسم الوظيفة ونسبة التوافق 2
    with col2:
        st.success("✅ مهندس شبكات (78% توافق)") # اسم الوظيفة ونسبة التوافق 3
        st.success("✅ مختبر اختباري (73% توافق)") # اسم الوظيفة ونسبة التوافق 4

    st.divider()
    
    col_skills_left, col_skills_right = st.columns(2)
    with col_skills_right:
        st.subheader("مهارات تمتلكها ✅") # عنوان مهارات المستخدم
        st.write("- تحليل البيانات \n- Python \n- Excel") # قائمة المهارات الحالية
    with col_skills_left:
        st.subheader("مهارات تحتاج تطوير 🟠") # عنوان مهارات للتطوير
        st.write("- Machine Learning \n- SQL المتقدم \n- إدارة المشاريع") # قائمة المهارات المطلوبة

    st.divider()
    st.subheader("تدريبات مقترحة 📚") # عنوان قسم التدريبات
    t1, t2, t3 = st.columns(3)
    t1.info("أساسيات البرمجة (مبتدئ)") # اسم التدريب 1
    t2.info("تحليل البيانات (متوسط)") # اسم التدريب 2
    t3.info("تصميم واجهات UI (متقدم)") # اسم التدريب 3

# --- شريط التنقل السفلي الثابت ---
st.markdown("""<div style='height: 100px;'></div>""", unsafe_allow_html=True) # مساحة فارغة لكي لا يغطي الشريط المحتوى
if st.button("🏠 العودة للرئيسية"): # زر الهوم الموجود في الشريط السفلي بالتصميم
    navigate_to('home')
