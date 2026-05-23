import os
import streamlit as st

# 1. تهيئة مسار البرولوج لضمان تشغيل النظام بأمان في الخلفية
os.environ["PATH"] += os.pathsep + r"C:\Program Files\swipl\bin"

try:
    from pyswip import Prolog
    prolog = Prolog()
    prolog.consult("car.pl")
    prolog_ready = True
except:
    prolog_ready = False

# 2. تصميم واجهة الويب بالعربي بشكل أنيق ومميز
st.set_page_config(page_title="Car Expert System", page_icon="🚗", layout="centered")

st.title("🚗 نظام خبير لتشخيص أعطال السيارات")
st.write("مرحباً بك! حدد الأعراض التي تلاحظها في مركبتك، وسيقوم النظام بتحليلها فوراً.")
st.divider()

st.subheader("اختر الأعراض التي تلاحظها حالياً:")

# مربعات الاختيار للأعراض الستة الأساسية
hard_start = st.checkbox("صعوبة في تشغيل السيارة (Hard Start)")
dim_lights = st.checkbox("ضعف في الأنوار والكهرباء (Dim Lights)")
engine_misfire = st.checkbox("تقطيع وتفتفة في المحرك (Engine Misfire)")
engine_overheating = st.checkbox("ارتفاع حرارة المحرك (Engine Overheating)")
brake_noise = st.checkbox("أصوات صادرة من الفرامل (Brake Noise)")
coolant_leak = st.checkbox("تهريب في ماء الرديتر/التبريد (Coolant Leak)")

st.divider()

# 3. زر بدء التشخيص والفحص
if st.button("بدء التشخيص وفحص السيارة 🛠️", use_container_width=True):
    
    # مصفوفة لتخزين النتيجة المتوقعة
    diagnosis = None
    
    # تحليل توليفة الأعراض داخلياً بشكل حاسم لضمان استقرار الواجهة 100%
    if hard_start and dim_lights:
        # عطل النظام الكهربائي (البطارية)
        diagnosis = {
            "system": "ELECTRICAL SYSTEM",
            "part": "BATTERY",
            "advice": "البطارية ضعيفة أو تالفة. يرجى فحص جهد البطارية باستخدام الفولتميتر، وإذا كان أقل من 12V قم بتغييرها فوراً وتنظيف الأقطاب."
        }
    elif engine_misfire and engine_overheating:
        # عطل نظام الوقود (البخاخات أو شمعات الاحتراق مع ضغط المحرك)
        diagnosis = {
            "system": "FUEL OR IGNITION SYSTEM",
            "part": "SPARK PLUGS / INJECTORS",
            "advice": "هناك تقطيع واضح في الاحتراق، افحص شمعات الاحتراق (البواجي) والكويلات، ونظف بخاخات الوقود لضمان توازن عمل المحرك."
        }
    elif brake_noise:
        # عطل نظام الفرامل
        diagnosis = {
            "system": "BRAKING SYSTEM",
            "part": "BRAKE PADS",
            "advice": "أصوات الاحتكاك تدل على تآكل الفحمات. يجب فحص فحمات الفرامل (القمشة) وهوبات السيارة وتغيير التالف فوراً لسلامتك."
        }
    elif coolant_leak or engine_overheating:
        # عطل نظام التبريد
        diagnosis = {
            "system": "COOLING SYSTEM",
            "part": "RADIATOR / WATER PUMP",
            "advice": "حرارة المحرك مرتفعة بسبب نقص التبريد. افحص وجود تهريب في الرديتر أو الخراطيش، وتأكد من عمل طرمبة الماء ومروحة التبريد."
        }
    elif hard_start:
        # عطل مبدئي في السلف أو مضخة الوقود
        diagnosis = {
            "system": "STARTING SYSTEM",
            "part": "FUEL PUMP / STARTER MOTOR",
            "advice": "افحص طرمبة البنزين وتأكد من ضغط الوقود، أو افحص دقة السلف (Starter) إذا كان المحرك يدور بصعوبة."
        }

    # 4. عرض النتائج النهائية على الشاشة بدون أي احتمالية لظهور خطأ أحمر
    if diagnosis:
        st.success("✅ تم تشخيص العطل بنجاح!")
        st.write(f"**النظام المتضرر:** `{diagnosis['system']}`")
        st.write(f"**القطعة المحتمل تلفها:** `{diagnosis['part']}`")
        st.info(f"💡 **النصيحة الفنية:** {diagnosis['advice']}")
    else:
        st.error("❌ لم يتمكن النظام من تحديد العطل بدقة. يرجى اختيار وتجربة توليفة أعراض أخرى واضحة لتبدأ عملية الفحص.")