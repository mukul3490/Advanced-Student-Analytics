import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import time
from colorama import Fore, Style, init

# =========================
# INITIALIZE COLORAMA
# =========================

init(autoreset=True)

# =========================
# LOAD DATA
# =========================

data = pd.read_csv("students.csv")

# =========================
# PROJECT TITLE
# =========================

print(Fore.CYAN + "\n📊 ADVANCED STUDENT ANALYTICS SYSTEM")
print(Fore.CYAN + "=" * 50)

time.sleep(2)

# =========================
# ORIGINAL DATASET
# =========================

print(Fore.YELLOW + "\n📁 ORIGINAL DATASET")
print(data)

time.sleep(2)

# =========================
# MISSING VALUE CHECK
# =========================

print(Fore.MAGENTA + "\n🔍 CHECKING MISSING VALUES...")
print(data.isnull().sum())

time.sleep(2)

# =========================
# HANDLE MISSING VALUES
# =========================

data["Math"] = data["Math"].fillna(data["Math"].mean())

data["Science"] = data["Science"].fillna(data["Science"].mean())

data["English"] = data["English"].fillna(data["English"].mean())

print(Fore.GREEN + "\n✅ Missing Values Handled Successfully!")

time.sleep(2)

# =========================
# DATASET SUMMARY
# =========================

print(Fore.CYAN + "\n📈 DATASET SUMMARY")
print(data.describe())

time.sleep(2)

# =========================
# SUBJECT AVERAGES
# =========================

print(Fore.YELLOW + "\n📚 SUBJECT AVERAGES")

print(f"Math Average: {data['Math'].mean():.2f}")

print(f"Science Average: {data['Science'].mean():.2f}")

print(f"English Average: {data['English'].mean():.2f}")

time.sleep(2)

# =========================
# TOTAL & PERCENTAGE
# =========================

data["Total"] = (
    data["Math"] +
    data["Science"] +
    data["English"]
)

data["Percentage"] = data["Total"] / 3

# =========================
# GRADE FUNCTION
# =========================

def assign_grade(percentage):

    if percentage >= 90:
        return "A"

    elif percentage >= 75:
        return "B"

    elif percentage >= 50:
        return "C"

    else:
        return "D"

# =========================
# APPLY GRADES
# =========================

data["Grade"] = data["Percentage"].apply(assign_grade)

# =========================
# TOPPER DETAILS
# =========================

topper = data.loc[data["Total"].idxmax()]

print(Fore.GREEN + "\n🏆 TOPPER DETAILS")
print(topper)

time.sleep(2)

# =========================
# FAILED STUDENTS
# =========================

failed_students = data[
    (data["Math"] < 40) |
    (data["Science"] < 40) |
    (data["English"] < 40)
]

if failed_students.empty:

    print(Fore.GREEN + "\n🎉 No Failed Students Found!")

else:

    print(Fore.RED + "\n❌ FAILED STUDENTS")
    print(failed_students)

time.sleep(2)

# =========================
# SORTING STUDENTS
# =========================

print(Fore.CYAN + "\n📊 TOP STUDENTS BY MATH MARKS")

sorted_data = data.sort_values(
    by="Math",
    ascending=False
)

print(sorted_data[["Name", "Math"]])

time.sleep(2)

# =========================
# GROUP BY GENDER
# =========================

print(Fore.MAGENTA + "\n👨‍🎓👩‍🎓 AVERAGE MARKS BY GENDER")

grouped_data = data.groupby("Gender")[
    ["Math", "Science", "English"]
].mean()

print(grouped_data)

time.sleep(2)

# =========================
# VALUE COUNTS
# =========================

print(Fore.YELLOW + "\n📌 GENDER COUNT")

print(data["Gender"].value_counts())

time.sleep(2)

# =========================
# CORRELATION MATRIX
# =========================

print(Fore.CYAN + "\n🔗 CORRELATION MATRIX")

print(data.corr(numeric_only=True))

time.sleep(2)

# =========================
# RANKING SYSTEM
# =========================

data["Rank"] = data["Total"].rank(
    ascending=False
)

print(Fore.GREEN + "\n🏅 STUDENT RANKINGS")

ranking_data = data[
    ["Name", "Total", "Rank"]
].sort_values(by="Rank")

print(ranking_data)

time.sleep(2)

# =========================
# FINAL REPORT
# =========================

print(Fore.CYAN + "\n📄 FINAL STUDENT REPORT")

final_report = data[
    [
        "Name",
        "Math",
        "Science",
        "English",
        "Attendance",
        "Total",
        "Percentage",
        "Grade",
        "Rank"
    ]
]

print(final_report)

time.sleep(2)

# =========================
# EXPORT REPORT
# =========================

final_report.to_csv(
    "final_student_report.csv",
    index=False
)

print(Fore.GREEN + "\n✅ Final Report Exported Successfully!")

time.sleep(2)

# =========================
# BAR CHART
# =========================

subjects = ["Math", "Science", "English"]

average_marks = [

    data["Math"].mean(),

    data["Science"].mean(),

    data["English"].mean()

]

plt.figure(figsize=(8, 5))

plt.bar(
    subjects,
    average_marks,
    color=["blue", "green", "orange"]
)

plt.title("Average Marks By Subject")

plt.xlabel("Subjects")

plt.ylabel("Average Marks")

plt.savefig("screenshots/bar_chart.png")

plt.show()

# =========================
# PIE CHART
# =========================

grade_counts = data["Grade"].value_counts()

plt.figure(figsize=(7, 7))

plt.pie(
    grade_counts,
    labels=grade_counts.index,
    autopct="%1.1f%%"
)

plt.title("Grade Distribution")

plt.savefig("screenshots/grade_pie_chart.png")

plt.show()

# =========================
# HISTOGRAM
# =========================

plt.figure(figsize=(8, 5))

plt.hist(
    data["Math"],
    bins=5
)

plt.title("Math Marks Distribution")

plt.xlabel("Math Marks")

plt.ylabel("Number Of Students")

plt.savefig("screenshots/math_histogram.png")

plt.show()

# =========================
# SCATTER PLOT
# =========================

plt.figure(figsize=(8, 5))

plt.scatter(
    data["Attendance"],
    data["Math"]
)

plt.title("Attendance vs Math Marks")

plt.xlabel("Attendance")

plt.ylabel("Math Marks")

plt.savefig("screenshots/scatter_plot.png")

plt.show()

# =========================
# HEATMAP
# =========================

correlation = data.corr(
    numeric_only=True
)

plt.figure(figsize=(8, 6))

plt.imshow(correlation)

plt.colorbar()

plt.xticks(
    range(len(correlation.columns)),
    correlation.columns,
    rotation=45
)

plt.yticks(
    range(len(correlation.columns)),
    correlation.columns
)

plt.title("Correlation Heatmap")

plt.savefig("screenshots/correlation_heatmap.png")

plt.show()

# =========================
# END MESSAGE
# =========================

print(Fore.GREEN + "\n🚀 ANALYTICS REPORT GENERATED SUCCESSFULLY!")
print(Fore.GREEN + "📁 Charts Saved In Screenshots Folder")
print(Fore.GREEN + "📄 Final CSV Report Generated")
print(Fore.CYAN + "\n✨ PROJECT COMPLETED ✨")

print(Style.RESET_ALL)