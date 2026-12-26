name = input("Type your name: ")
print("Welcome", name, "to the adventure game")

answer = input("You have come over to a dirt road and you can go left or right. Which way would you like to go? ").lower()

if answer == "left":
    answer = input("You came to a river now, you can walk around it or swim across. Type walk to walk and swim to swim: ")
    if answer == "swim":
         print("You swam across it and you were eaten by an alligator")
         finding_you =input(f"Are you finding {name} (yes/no)?: ").lower()

         if finding_you== "yes":
               print("I think he was dead!")
               asking =input("Emotional questions (What did you say/what are you talking about?): ")


               if asking == "What did you say?":
                    print("That's what I exactly said!")
               elif asking == "What are you talking about?":
                    print("Yes! I said what you exactly heard!")
               else:
                    print("Please, give the attention on what is asked")

         elif finding_you == "no":
              print("Ohh, fine!")
              asking_back =input("asking questions back (why): ")
              if asking_back == "why":
                  print("Beacuse someone was eaten by the alligator a few days ago")
              else:
                   print("Wrong")
         else:
              print("Incorrect")


    elif answer == "walk":
         print("You walked for many miles and ran out water")
         Police =input("Do you have any relevant info about someone who was lost at this forest(Yes/No): ").lower()
         if answer == "yes":
              print("We are requesting you to share it with us")
              sharing_info =input("Share the info, please(He ran out water/I think he fainted because he walked so far and ran out the water): ").lower()
              print("Ohh shit!")

         elif answer == "no":
              print("Fine, Thanks")
              print("Please, it's a very serious problem and contact us on this no.0177878 if you find some info")

         else:
          print("Give the right answer, please!")


    else:
         print("Not a valid option. You lost")

elif answer == "right":
     answer =input("You came to a bridge now which is dangerous.Do you want to cross it or head back(cross/back)? ")

     if answer == "back":
          print("You went back and you found a tiger on the way back")

          asking_tiger =input("Who are you (I am the king tiger of this forest/Hey, I am a tiger)?: ")
          if asking_tiger == "I am the king tiger of this forest":
               print("seriously! and what are you gonna do with me now?")

               tiger =input("I am gonna eat you (I have not eaten for so many days/Ready for my lunch): ")
               if tiger == "I have not eaten for so many days":
                     print("Are you really gonna eat me?")
                     tiger =input("I am so hungry (Sorry, Yes!): ")

               elif tiger =="Ready for my lunch":
                    print("No!, please and let me help you some")
                    tiger =input ("What!!??")
                    print("Thanks yar and I will let you go")
          
               else:
                    print("Try to answer correctly\nThanks")

          elif asking_tiger == "Hey, I am a tiger":
               print("Yes, I know!")
               tiger =input("What are you doing here in my forest(Visiting/Just finding a way out of it)?: ")
               if tiger =="Visiting":
                    print("Ohh, good and good luck with the visiting")

               elif tiger =="Just finding a way out of it":
                    print("Fine, let me help you find a way out")
                    U =input("You: ")
                    print("No problem")
               else:
                    print("Answer is incorrect!")

          else:
               print("Sorry!, Not an answer")
               
               


     elif answer == "cross":
          answer =input("You crossed the bridge and found a stranger. Do you talk with the stranger(yes/no)? ")

          if answer == "yes":
               print("You talked to the stranger and got some gold.You Win!")

          elif answer == "no":
               print("You ignored the stranger and he got angry. You Lost!")

          else:
               print("Not a valid option. You lost!")
     else:
          print("Try again!")
else:
     print("Not a valid option.You Lost!")
print("Thank you for trying", name)
        
     

