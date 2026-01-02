# elevator_helper.py
# مساعد صيانة الأسانسير - مبني على خبرة حقيقية 👨‍🔧
# الإصدار 1.1 - تم إضافة أعطال الكنترول

print("مرحبا! أنا مساعد صيانة الأسانسير 🚀")
print("هقولك خطوات تشخيص بناءً على الأعراض.\n")

problem = input("إيه المشكلة الرئيسية؟ (مثل: توقف، صوت، باب، بطيء، كنترول، إنفرتر، كارت، خطأ)\n> ").strip().lower()

if "توقف" in problem or "وقف" in problem or "stop" in problem:
    print("\n🔴 تحقق من:")
    print("1. الكهرباء والفيوزات")
    print("2. حساسات الأمان (safety circuit)")
    print("3. الفرامل (brake)")
    print("4. زر الطوارئ أو overload")

elif "صوت" in problem or "noise" in problem:
    print("\n🔧 تحقق من:")
    print("1. الموتور والجير بوكس")
    print("2. البكرات والحبال/الأحزمة")
    print("3. المكابح")
    print("4. دهان الأجزاء المتحركة")

elif "باب" in problem or "door" in problem:
    print("\n🚪 تحقق من:")
    print("1. حساسات الباب (photocell أو infrared)")
    print("2. موتور الباب")
    print("3. المفصلات والتراك")
    print("4. اللوك الكهربائي")

elif "بطيء" in problem or "بطئ" in problem or "slow" in problem:
    print("\n🐌 تحقق من:")
    print("1. الحمل الزائد")
    print("2. دهان الجايدات والرولرات")
    print("3. الإنفرتر أو الموتور")
    print("4. الكابلات والتوصيلات")

elif "كنترول" in problem or "كونترول" in problem or "control" in problem or "كارت" in problem or "card" in problem or "إنفرتر" in problem or "inverter" in problem or "خطأ" in problem or "error" in problem:
    print("\n🖥️ أعطال الكنترول والإلكترونيات - تحقق من:")
    print("1. الكهرباء الواصلة للوحة الكنترول (220V أو 24V)")
    print("2. الفيوزات والريليهات داخل اللوحة")
    print("3. شاشة العرض أو كود الخطأ (Error Code) لو موجود")
    print("4. الكروت الإلكترونية (CPU card, drive card) – هل في لمبات حمراء؟")
    print("5. الإنفرتر (VFD) – تحقق من كود الخطأ على الشاشة بتاعته")
    print("6. الكابلات بين الكنترول والموتور/الحساسات (قطع أو تلامس)")
    print("7. البطارية الاحتياطية للطوارئ لو موجودة")
    print("8. ريستارت اللوحة (افصل الكهرباء دقيقة وارجع شغل)")

else:
    print("\nمش عارف المشكلة بالضبط، وصفها أكتر (مثل كود خطأ معين) وأحاول أساعدك.")

print("\nخلصنا! لو عايز تضيف أعطال تانية من خبرتك، قولي 😊")