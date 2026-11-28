import pandas as pd
'''name=["A","B","C","D","E","F","G","H","I","J"]
age=[23,56,55,34,29,67,19,18,45,77]
sal=[10000,15000,5000,4000,6000,7500,8000,9900,35000,66000]
dept=["HR","Tester","Developer","IT","Analysis",
      "PowerBI","Powerapps","IT","HR","Devops"]
yop=[1,5,8,3,9,11,33,31,45,2]
data={"NAME":name,"AGE":age,"SAL":sal,"DEPT":dept,"YOE":yop}
x=pd.DataFrame(data)
print(x)
print()'''
'''
print(x.insert(4,"Location", ["P","M","N","Y","L","K","W","S","P","T"]))
print(x)

print(x.describe(), "DESCRIBE")
print()
print(x.describe(include="number"),"Number()")#It will highlight only numeric column
print()
print(x.describe(include="object"),"object()")#It will highlight only object column
print()
print(x.describe(include="all"),"all()") # It will highlight all column 

print(x.assign(T1 = [10,20,30,40,50,60,70,80,90,100],
               T2 = [11,12,13,14,15,16,17,18,19,20])) #We can assign multiple column using assign function
#but it will bw added in the last
==================================================
x["Total"] = x["SAL"] + 100 #Incresing salary with 100 rupees to every employ
print(x)

==============================================
print(x.rename(columns = {"DEPT":"DEPARTMENT", 
                          "NAME":"N",
                          "AGE":"A"}))
                          
===============================================================

print(x.drop([3,7], inplace = True))
print(x)

print(x)'''
'''
print(x["SAL"].replace(4000,5555))
print()
print(x["SAL"].replace({4000:5555,6000:8888}))'''

'''print(x["SAL"].sum(), "Sum")
print(x["SAL"].mean(), "Mean")
print(x["SAL"].mode(), 'Mode')
print(x["SAL"].median(), 'median')
print(x["SAL"].max(),'Max')
print(x["SAL"].agg(["sum","mean","median","max","min","count"]))'''

'''
print(x["SAL"].isnull())
print()
print(x["SAL"].count())
print()
print(x["SAL"].unique())

print(x["SAL"].astype("float"))'''

'''
sname = ['Ravi',None, "Joy",None]
sub = [None, "Java",None,"PowerBI"]
score = [45,None,47,None]
details = pd.DataFrame({"SNAME":sname,"SUB":sub,"Score":score})
print(details)
print()

print(details.fillna(333), "Simple") #It will fill none value with the other functions
print()
#Fillna has two types 
# 1)ffill()-Forward fill
print(details.ffill(), "Ffill")
print()
#2) bfill - Backward fill
print(details.bfill(), "Bfill")
print()
print(details.dropna())

print(details.isnull())
print()
print(details.notnull())
print()
-----------------------------------------------------------------
'''
'''
d=pd.DataFrame({"ID":[100,200,300,400,500,200]})
print(d)
print()
print(d[d.duplicated()])
print()
print(d.drop_duplicates())
print()
'''
