# Sape and Stats: Shape, mean, min, max to 1 decimal
# Hottest Day: Index with argmax, then its tempreture
# Warm Days: howw many days above 20 celcious and their values
# Two Weeks: resape to (2, 7); average per week with axis=1 

# import numpy as np

# temps = np.array([22.1, 24.3, 19.8, 25.0, 23.4, 21.7, 20.9,
#                   23.8, 26.1, 24.9, 22.2, 19.5, 21.0, 25.6])


# print(temps.shape, temps.mean().round(1), temps.min(), temps.max())
# i = temps.argmax()

# print(i,temps[i])
# warm = temps[temps > 24]
# print(len(warm), warm)
# print(temps.reshape(2, 7).mean(axis=1).round(2))


# print("Shape: ", temps.shape)
# print("Mean: ", round(np.mean(temps),1))
# print("Minimum: ", round(np.min(temps),1))
# print("Maximum: ", round(np.max(temps),1))

# hottest_index = np.argmax(temps)
# hottest_temp = temps[hottest_index]

# print("\nHottest Index: ", hottest_index)
# print("Hottest Tempreture: ", hottest_temp)

# warm_days = temps > 20
# print("\nNumber of Warm Days: ", len(warm_days))
# print("Warm Days Tempreture: ", warm_days)

# # Two Weeks: reshape to (2, 7); average per week with axis=1 

# weekly_temps = temps.reshape(2,7)

# print("n]\"Two Weeks Tempreture: ")
# print(weekly_temps)

import numpy as np

names = np.array(["Sita", "Ram", "Gita", "Hari"])
marks = np.array([[78, 85, 92], [64, 70, 58],
                  [88, 91, 79], [45, 52, 61]])
subjects = np.array(["Maths", "Science", "English"])

# Averages per student and per subject with 2 decimals

students_avg = marks.mean(axis=1).round(2)
subject_avg = marks.mean(axis=0),round(2)

print(students_avg, subject_avg)

# print()
# for name, avg in zip(names, students_avg):
#     print(name, avg)

# Top student : name with highest average

# top_index = students_avg.argmax()

print(names[students_avg.argmax()])


# print(names[top_index], top_index)

# Failures: how many marks are below 50

low = marks < 50
print(low.sum(), names[low.any(axis=1)])


# failures = np.sum(marks < 50)
# print(failures)

# Grace Marks: add 5 to English only, capped at 100

marks[:, 2] = np.minimum(marks[:,2] + 5, 100)

print(marks[:, 2])