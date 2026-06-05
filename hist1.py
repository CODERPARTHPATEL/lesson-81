import matplotlib.pyplot as plt

blood_sugar_men = [113,85,90,150,149,88,93,115,135,80,77,82,129]


blood_sugar_women = [111,112,113,114,115,116,117,118,119,120,121,122,123]

type = [blood_sugar_men,blood_sugar_women]
color = ['g','r']#the colours green & redto define which one men an witch one women
label = ['men','women']
bins = [80,100,125,150]
plt.xlabel('blood sugar range')
plt.ylabel('total no.of patients')




plt.hist(type, bins=bins, width=0.95,color = color,label=label,orientation='horizontal')# wht side the graph will be (horisontal or vertical)


plt.title('blood sugar level chart')
plt.legend()
plt.show()