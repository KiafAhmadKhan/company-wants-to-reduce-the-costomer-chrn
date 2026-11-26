###-----------------------------------problem statement-----------------------------------###
###'''A tele Comnication company wants to reduce the costomer chrn,
### by identifing the costomer risk of leaving.
### they have a historical behaviour and want to predict which costomer are mostly like to churn.'''
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score , classification_report 
data={'age':[18,23,28,32,37,42,47,52,57],'monthly_charges':[77,95,65,41,54,55,44,99,66],'churn':[1,0,1,0,1,0,1,0,1]}
df=pd.DataFrame(data)
# print(df)
x=df[['age','monthly_charges']]
y=df['churn']
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)
SVC_model1=SVC(kernel='linear',C=1.0) ##default regularization parameter = 1.0
SVC_model1.fit(x_train,y_train)
y_pred=SVC_model1.predict(x_test)
accruracy1=accuracy_score(y_test,y_pred)
print(accruracy1)
report= classification_report(y_test,y_pred)
print(report)
name=input('enter costommer name:')
user_age=float(input('enter costomer age:'))
user_monthly_charges=float(input('enter monthly charges on rechage:'))
user_input_data= np.array([[user_age,user_monthly_charges]])
pridiction= SVC_model1.predict(user_input_data)
if pridiction[0]==0:
    print('costomer stay')
else:
    print('coustomer will not stay')