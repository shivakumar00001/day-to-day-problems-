print("Celsius to Fahrenheit Converter")
cel_text= input("Enter temperature in Celsius:")
cel = float(cel_text)
fh = cel *9/5+32
fh = round(fh,1)
print(str(cel) + "C is " + str(fh) +"F")