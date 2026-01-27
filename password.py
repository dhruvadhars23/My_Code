password = input("Enter a your password:")
score = 0
missing =[]

if len(password) >=9:
    score +=1
else:
    missing.append ("length")
    
if any (char.isupper() for char in password):
    score +=1
else:
    missing.append ("uppercase letter")
    
if any  (char.islower() for char in password):
    score+=1
else:
    missing.append ("lowercase letter")
    
if any (char.isdigit() for char in password):
    score+=1
else:
    missing.append("digit missing")
    
special_characters="!@#$%^&*"
if any (char in special_characters for char in password):
    score+=1
else:
    missing.append("special character")
    
if score <=2:
    strength="weak"
elif score <4:
      strength="medium"
    
else:
    strength="strong"
    
print("\npassword strength:", strength)
if missing:
    print("missing:")
    for item in missing:
         print("-", item)   
else:
    print("Shabbash mere bete!")
    
    
    