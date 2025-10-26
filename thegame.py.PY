Name= input("Type Your Name:")
print("Welcome",Name,"To 'THE PATH OF THE BRAVE'")

ANSWER=input("A Legendary Gold Coin Is Hidden Deep Within The Valley... Waiting For The One Brave Enough To Find It. As You Journey Ahead, Three Paths Unfold Before You — Left, Right, and Straight. Which Path Will You Choose?:")
        
if ANSWER=="Straight":
    ANSWER= input("You come across a Wide, Glimmering River blocking your way. You can either Walk around it or Swim across to the other side. Which will you choose?(Type Walk to Walk around or Swim to Swim across.):")
    if ANSWER=="Swim":
         print("You stepped into the River and start swimming across. Suddenly, a huge Crocodile rises from the water and pulls you down before you can react. You Lose!")
    elif ANSWER== "Walk":
        print("You decided to walk around the River, but the burning heat and long distance drained your energy. Exhausted and Thirsty, you collapse before reaching the other side. You Lose!")
    else:
        print("It Is a Invalid Option, You Lose!")

if ANSWER=="Right":
    ANSWER= input("You take the Right path and enter a Dense, Mysterious Forest. As you Explore, you notice two intriguing places ahead — a Dark Cave and a sturdy Tree House high among the branches. Which one will you choose to enter?(Type Cave or Tree House):")
    if ANSWER=="Cave":
       print("You step into the dark Cave, the shadows closing in around you. Suddenly, a fierce Lion leaps from the darkness and attacks. You Lose!.")
    elif ANSWER=="Tree House":
       print("You climb into the Treehouse, but the wooden Branches creak dangerously. Suddenly, the Treehouse collapses, and you fall. You Lose!.")
    else:
       print("It Is a Invalid Option, You Lose!")


elif ANSWER=="Left":
     ANSWER= input("You walk deeper along the left path and come across an Old, Creaking Bridge over a deep ravine. You can either cross the Bridge or Turn Back. Which will you choose? (Type Cross or Back):")
     if ANSWER== "Back":
        print("You decide to turn back, retracing your steps along the path. Unfortunately, your hesitation costs you. You Lose!")
     elif ANSWER== "Cross":
        ANSWER=input("You carefully cross the Bridge and reach the other side safely. Ahead, you see a stranger standing in the path. Do you want to talk to him? (Type Yes or No):")
        if ANSWER== "No":
            print("You choose not to talk to the stranger. He looks offended by your silence, and without his guidance, you lose your way. You Lose!")
        elif ANSWER== "Yes":
            ANSWER= input("You decide to talk to the stranger. He points ahead and shows you three doors. Which one will you choose? (Type Door 1 or Door 2 or Door 3):")
            if ANSWER== "Door 1":
               print("Stands quietly, with a pile of ordinary stones inside. You try to take them, but they crumble in your hands. You Lose!")  
            if ANSWER== "Door 2":
                print ("Glows faintly, revealing a pile of shining gold within. You take it — the legendary treasure is yours. 'Congratulations, You WIN!!'")  
            elif ANSWER== "Door 3":
                print("Creaks open to show a tangle of vines and broken branches. As you step inside, you get trapped in the thorns. You Lose!")
            else:
                 print("It Is a Invalid Option, You Lose!")
        else:
               print("It Is a Invalid Option, You Lose!")
     else:
          print("It Is a Invalid Option, You Lose!")
else:
       print("It Is a Invalid Option, You Lose!")


print("Thank You For Playing", Name)