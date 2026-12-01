import sys
def eligible(days):
    return days<=7 and days>=0
if __name__=='__main__':
    name=sys.argv[1]
    p_name=sys.argv[2]
    p_num=sys.argv[3]
    days=float(sys.argv[4])
    print("name:",name)
    print("product name:",p_name)
    print("product number:",p_num)
    print("Eligible status:",eligible(days))