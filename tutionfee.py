fee=2000;
print("10 year Fee table ");
for val in range(1,11):
    print(val,"Year =",fee);
    incr=fee*0.08;
    fee=fee+incr;
   
