class DobException(Exception):
    def __init__(self,msg):
        print(msg)


try:
    age = int(input("Enter you year of DOB : "))
    if 2026-age>=20 and 2026-age<=30:
        print("Valid AGe")
    else:
        raise DobException("Age not valid")
except DobException:
    print("Age is beyond limit")
