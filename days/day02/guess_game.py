import random
secret=random.randint(1,100)   
for attempt in range(1, 8):
        guess = int(input("Your guess: "))
        if guess == secret:
                print(f"Correct! You got it in {attempt} attempts")
                break
        elif guess>secret:
                print("Too high")
        elif guess<secret:
                print("Too low")

else:
                print("wrong attempt")
                
    
                
print(secret)