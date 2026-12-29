# # # import numpy as np 
# # # print(np.__version__)

# # # temps = np.array([22.1, 2.3, 19.8, 25.0, 23.4])
# # # print(temps)
# # # print(type(temps))


# # import numpy as np

# # marks = np.array([[78,85,92],
# #                   [64,78,58],
# #                   [88,91,79],
# #                   [45,52,61]])

# # print(marks[2,1])
# # print(marks[:,0])
# # print(marks[1])
# # print(marks[:2,1:])


# import numpy as np

# # temps = np.array([22.1,24.3,19.8,25.0])
# # first_two = temps[:2]
# # # first_two[0] = 99.0
# # print(temps)
# # print(first_two)

# # safe = temps[:2].copy()
# # safe[0] = 0.0
# # print(temps)
# # print(safe)


# # names = np.array(["Sita", "ram", "Gita", "Hari"])
# # maths = np.array([78, 64, 88, 45,])

# # print(names[maths >= 70])
# # print((maths >= 40).all(), (maths >= 90).any())
# # print(np.count_nonzero(maths < 50), (maths < 50).sum())

import numpy as np

maths = np.array([78, 64, 88, 45, 32])
capped = np.where(maths < 40, 40, maths)
result = np.where(capped >= 40, "Pass", "Fail")
print(result)
print(capped)
print(np.where(maths < 50))

# import numpy as np

# amounts = np.array([3600, -50, 4200, 0, -10])
# amounts[amounts < 0] = 1
# print(amounts)
