from matplotlib import pyplot as pt
x=[1,2,3,4,5]
y=[2,4,6,8,10]
pt.plot(x,y,color='blue',marker='o',linestyle='--',lable='line A')
pt.xlabel('X-axis')
pt.ylabel('Y-axis')
pt.title("simple line chart")
pt.show()