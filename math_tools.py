import math
def safe_float(text):

    for n in text:
     try:     
        return float(text)
    
     except:
        return "None"
    print(n)

x=[123,234,"df"]
print(safe_float(x))