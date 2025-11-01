h1=int(input("enter first hr value:"))
m1=int(input("enter first min value:"))
s1=int(input("enter first sec. value:"))
h2=int(input("enter second hr value:"))
m2=int(input("enter second min value:"))
s2=int(input("enter second sec. value:"))
h3=h1+h2
m3=m1+m2
s3=s1+s2
if s3>=60:
    x=int(s3/60)
else:
    x=s3
if m3>=60:
    y=int(m3/60)
else:
    y=m3
print(f"{h3} hours,{y} minutes and {x} seconds")

