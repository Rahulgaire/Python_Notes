try:
    a=3
    if a<4:
        b=a/(a-2)
        print("Value of b=",b)
        """Error occured and handled in below"""
        b=a/(a-3)
        print("Value of b=",b)
except (ZeroDivisionError,NameError):
    print("Error Occured and handled")
