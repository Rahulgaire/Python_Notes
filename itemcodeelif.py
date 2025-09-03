icode=int(input("Enter Item Code ="));
qty=int(input("Enter Quantity ="));
if icode==3:
    r=800;
elif icode==5:
    r=1000;
elif icode==2:
    r=1500;
else:
    r=2000;
bamt=r*qty;
print("Item code =",icode);
print("Quantity =",qty);
print("Rate =",r);
print("Bill Amount =",bamt);
