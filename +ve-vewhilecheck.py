a=1;
count1=0;
count2=0;
while a<=10:
    num=int(input("Enter 10 Integers"));
    if num>0:
        count1=count1+1;
    else:
        count2=count2+1;
    a=a+1;
print("Positive Integers =",count1);
print("Negative Integers =",count2);
