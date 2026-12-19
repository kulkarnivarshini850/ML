Import matplotlib.pyplot as plt

#Sampledata
x=[1,2,3,4]
y=[10,15,7,20]
               #Createalineplot
plt.plot(x,y,marker='o',label='Sales')
plt.xlabel('Month')
plt.ylabel('Revenue')
plt.title('MonthlySales')
plt.legend()
          plt.show()