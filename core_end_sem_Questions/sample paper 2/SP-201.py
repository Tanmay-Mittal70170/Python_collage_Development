def Calculate_fare(km):
    if km<=5:
        fare=km*20
    elif km>5 and km<=15:
        fare=5*20+(km-5)*15
    elif km>15:
        fare=5*20+10*15+(km-15)*10

    return fare
