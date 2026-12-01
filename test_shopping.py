from shopping import eligible
def test_normal():assert eligible(5)==True
def test_late():assert eligible(8)==False