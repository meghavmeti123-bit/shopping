from shopping import eligible
def test_normal():assert eligible(5)==True
def test_late():assert eligible(8)==False
def test_negative():assert eligible(-1)==False