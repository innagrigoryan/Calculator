import math


def calculate():
    while True:
        try:
           gorcoxutyun = int(input("ընտրել գործողությունը \n(1-գումարում, 2-հանում, 3-բազմապատկում, 4-բաժանում, 5-աստիճանի բարձ․, 6-քառակուսի արմատ, 7-ավարտ)\n"))
        except ValueError:
            print("մուտքագրել թիվ (1-7)")
            continue     #GPT
        if gorcoxutyun in [1, 2, 3, 4, 5]:
            try:
                tiv1 = int(input("Ասա առաջին թիվը "))
                tiv2 = int(input("Ասա երկրորդ թիվը "))
            except ValueError:
                print("Մուտքագրել թիվ")
                continue
            if gorcoxutyun == 1:
                result = tiv1 + tiv2
                
            if gorcoxutyun == 2:
                result = tiv1 - tiv2
            if gorcoxutyun == 3:
                result = tiv1 * tiv2
            if gorcoxutyun == 4:
                result = tiv1 / tiv2
            if gorcoxutyun == 5:
                result = math.pow(tiv1, tiv2)
            print(result)
        elif gorcoxutyun == 6:
            try:
               tiv = int(input("մուտքադգրել թիվը   "))
            except ValueError:
                print("Մուտքագրել թիվ")
                continue
            result = math.sqrt(tiv)
            print(result)
        elif gorcoxutyun == 7:
            print("ավարտ")
            break
        else:
            print("Մուտքագրել 1-7 հնարավոր տարբերակներից մեկը ")

    return result
print(calculate())