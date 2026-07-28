import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#numpy:ID arry,mean,sum,reshape
arr = np.array([1,2,3,4,5,6,7,8,9,10])
print("array:",arr)
print("mean:",np.mean(arr))
print("sum:",np.sum(arr))
arr_reshaped = arr.reshape(2,5)
print("reshaped to 2x5:\n",arr_reshaped)

  #element-wise arithmetic
arr1 = np.arry([1,2,3,4])
arr2 = np.arry([5,6,7,8])
print("addition:",arr1 + arr2)
print("subtraction:",arr1 - arr2)
print("multiplication:",arr1 * arr2)
print("modulo:",arr1 % arr2)

  #pandas dataframe
data ={
    "student":["Alice","Lesly","Escoo","Edgar","Mwungu"],
    "age":[20,22,23,22,20],
    "marks":[85,70,90,65,78],
    "grade":["A","B","A","c","B"]
}
df = pd.dataframe(data)
print("dataframe:\n",df)

  #filter marks >50
filtered = df[df["marks"]>50]
print("filtered(marks>50):\n",filtered)

  #bar chart
plt.figure()
plt.bar(df["student"],df["marks"])
plt.title("student marks")
plt.xlabel("student")
plt.ylabel("marks")
plt.show()

 #line graph
days = ["Mon","Tue","Wed","Thur","Fri","Sat","Sun"]
values = [5,7,6,8,9,7,10]
plt.figure()
plt.plot(days,values,markers="0")
plt.title("weekly trend")
plt.xlabel("day")
plt.ylabel("values")
plt.savefig("trend.png")
print("line graph saved as trend.png")

