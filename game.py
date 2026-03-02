secret=2
guess=None
while guess != secret:
    guess=int(input ("enter a number:"))
    if guess==secret:
        print("you win!")
    elif guess>secret:
        print("too high looser shaata")
    else:
        guess<secret
        print("too low looser shaata")
        