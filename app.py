
import streamlit as st


CITIES = [
    "თბილისი", "ბათუმი", "ქუთაისი", "რუსთავი", "გორი", "ზუგდიდი",
    "ფოთი", "თელავი", "ახალციხე",  "სხვა",
]
LANGUAGES = ["Python", "JavaScript", "Java", "C#", "C++", "Go", "სხვა"]


if "students" not in st.session_state:
    st.session_state.students = []

students = st.session_state.students
scores = [student["ქულა"] for student in students]
average = sum(scores) / len(scores) if scores else None


def show_home():
    st.title("🎓 სტუდენტების მართვის სისტემა")
    st.markdown(
        "აქ შეგიძლია დაამატო სტუდენტი, გაფილტრო სია ქალაქის მიხედვით "
        "და შეადარო სტუდენტების ქულები. გვერდი აირჩიე მარცხენა მენიუდან."
    )

    first, second, third = st.columns(3)
    with first:
        st.metric("სტუდენტების რაოდენობა", len(students), border=True)
    with second:
        st.metric("საშუალო ქულა", f"{average:.2f}" if scores else "—", border=True)
    with third:
        st.metric("საუკეთესო ქულა", max(scores) if scores else "—", border=True)



def show_add_student():
    st.title("➕ სტუდენტის დამატება")

    if st.session_state.pop("saved", False):
        st.success("სტუდენტი წარმატებით დაემატა სიას.")

    
    with st.form(f"student_form_{len(students)}"):
        name = st.text_input("სახელი და გვარი", placeholder="მაგ. ნინო ბერიძე")
        left, right = st.columns(2)
        with left:
            age = st.number_input("ასაკი", min_value=10, max_value=100, value=18)
        with right:
            city = st.selectbox("ქალაქი", CITIES)

        language = st.radio("პროგრამირების ენა", LANGUAGES, horizontal=True)
        score = st.slider("შეფასება (0–100)", min_value=0, max_value=100, value=50)
        comment = st.text_area("დამატებითი კომენტარი", placeholder="არასავალდებულო")
        submitted = st.form_submit_button("სტუდენტის დამატება", type="primary")

    if submitted:
        name = name.strip()
        if not name:
            st.error("შეიყვანე სტუდენტის სახელი და გვარი.")
        elif not 10 <= age <= 100:
            st.error("ასაკი უნდა იყოს 10-დან 100 წლამდე.")
        elif not 0 <= score <= 100:
            st.error("შეფასება უნდა იყოს 0-დან 100 ქულამდე.")
        else:
            student = {
                "სახელი და გვარი": name,
                "ასაკი": age,
                "ქალაქი": city,
                "პროგრამირების ენა": language,
                "ქულა": score,
                "კომენტარი": comment.strip(),
            }
            students.append(student)
            st.session_state.saved = True
            st.rerun()


def show_students():
    st.title("📋 სტუდენტების სია")
    if not students:
        st.info("ჯერ არცერთი სტუდენტი არ არის დამატებული.")
        return

    cities = sorted({student["ქალაქი"] for student in students})
    selected_city = st.selectbox("გაფილტრე ქალაქის მიხედვით", ["ყველა ქალაქი"] + cities)

    if selected_city == "ყველა ქალაქი":
        filtered = students
    else:
        filtered = [s for s in students if s["ქალაქი"] == selected_city]

    st.write(f"ნაჩვენებია {len(filtered)} სტუდენტი სულ {len(students)}-დან.")
    st.dataframe(filtered, hide_index=True, width="stretch")

    st.subheader("სტუდენტების დეტალები")
    for student in filtered:
        with st.expander(f"{student['სახელი და გვარი']} · {student['ქულა']} ქულა"):
            st.write(f"ასაკი — {student['ასაკი']} წელი")
            st.write(f"ქალაქი — {student['ქალაქი']}")
            st.write(f"პროგრამირების ენა — {student['პროგრამირების ენა']}")
            st.write(f"შეფასება — {student['ქულა']} / 100")
            st.text(student["კომენტარი"] or "კომენტარი არ არის.")


def show_statistics():
    st.title("📊 სტატისტიკა")
    if not students:
        st.info("სტატისტიკის სანახავად დაამატე ერთი სტუდენტი მაინც.")
        return

    high_scores = [score for score in scores if score >= 90]
    first, second, third, fourth = st.columns(4)
    with first:
        st.metric("საშუალო ქულა", f"{average:.2f}", border=True)
    with second:
        st.metric("უმაღლესი ქულა", max(scores), border=True)
    with third:
        st.metric("უმდაბლესი ქულა", min(scores), border=True)
    with fourth:
        st.metric("სტუდენტები 90+ ქულით", len(high_scores), border=True)

    
    names = [f"{i}. {s['სახელი და გვარი']}" for i, s in enumerate(students, start=1)]
    st.subheader("ქულების შედარება")
    st.bar_chart(
        {"სტუდენტი": names, "ქულა": scores},
        x="სტუდენტი", y="ქულა", horizontal=True, sort=False,
        color="#0D9488", height=max(220, 35 * len(students) + 80),
    )

    st.subheader("შეფასებები დამატების თანმიმდევრობით")
    if len(scores) == 1:
        st.caption("ხაზი გამოჩნდება მეორე სტუდენტის დამატების შემდეგ.")
    st.line_chart(
        {"ნომერი": list(range(1, len(scores) + 1)), "ქულა": scores},
        x="ნომერი", y="ქულა", x_label="სტუდენტის რიგითი ნომერი",
        color="#4575DB", height=300,
    )



with st.sidebar:
    st.header("🎓 სტუდენტები")
    page = st.radio(
        "ნავიგაცია",
        ["🏠 მთავარი", "➕ სტუდენტის დამატება", "📋 სტუდენტების სია", "📊 სტატისტიკა"],
    )
    st.divider()


if page == "🏠 მთავარი":
    show_home()
elif page == "➕ სტუდენტის დამატება":
    show_add_student()
elif page == "📋 სტუდენტების სია":
    show_students()
else:
    show_statistics()
