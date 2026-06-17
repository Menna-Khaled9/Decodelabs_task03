import tkinter as tk
from tkinter import ttk
from recommendations import courses

root = tk.Tk()

root.title("AI Course Recommendation System")
root.geometry("700x500")
root.configure(bg="#f4f6f9")

title = tk.Label(
    root,
    text=" AI Course Recommendation System",
    font=("Segoe UI", 20, "bold"),
    bg="#f4f6f9"
)

title.pack(pady=20)

label = tk.Label(
    root,
    text="Select Your Interest",
    font=("Segoe UI", 12),
    bg="#f4f6f9"
)

label.pack()

combo = ttk.Combobox(
    root,
    values=list(courses.keys()),
    width=40
)

combo.pack(pady=10)


result_box = tk.Text(
    root,
    height=12,
    width=60,
    font=("Segoe UI", 11)
)

result_box.pack(pady=20)


def recommend():

    result_box.delete(1.0, tk.END)

    interest = combo.get()

    if interest in courses:

        result_box.insert(
            tk.END,
            f"Recommended Courses for {interest}\n\n"
        )

        for course in courses[interest]:

            result_box.insert(
                tk.END,
                f"📚 {course}\n"
            )

    else:

        result_box.insert(
            tk.END,
            "Please select an interest."
        )


button = tk.Button(
    root,
    text="Get Recommendations",
    command=recommend,
    bg="#4F46E5",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    padx=15,
    pady=8
)

button.pack()

root.mainloop()