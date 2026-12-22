one_piece_score = 0
Naruto_score = 0
Dragon_Ball_score = 0
total_score = 0
name = input("What is your name?\n")
print("hello,\n",name)
anime_rating = int(input("What do you rate anime out of 10?\n"))
if anime_rating >= 5:
    print("You seem to like it quite a bit, nice i like it too!!!\n")
elif anime_rating < 5:
    print("Guess you don't like it that much...")
else:
    print("this is not in the scale but it doesn't matter\n")
print("One piece questions:")
willing = input("Before I give you the questions, do you actually want to participate? (y/n)\n").lower()
if willing == "y":
    print("ok, here are your questions:\n")
    print("Easy mode:")
    
    
    ans1 = input("Who is the king of the pirates?\nA. Monkey D. Luffy\nB. Gol D. Roger\nC. Joyboy\nD. Imu\n E. Roanoa Zoro\n").lower()
    if ans1 == "a":
        print("Sorry, this answer is wrong,\n your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)  
    elif ans1 == "b":
        one_piece_score += 1
        total_score += 1
        print("Correct, well done you got this point,\n your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)
    elif ans1 == "c":
        print("sorry this is wrong, joyboy was once the king technically but not anymore,\n your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)
    elif ans1 == "d":
        print("sorry this is wrong, imu is not the king of the pirates,\n your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)
    elif ans1 == "e":
        print("sorry this is wrong, zoro is not the king of the pirates,\n he is luffy's first mate, your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)
    else:
        print("this is incorrect, sorry")

    ans2 = input("Who is the navigator of Luffy's crew ?\nA. Vinsmoke Sanji\nB. Roanoa Zoro\nC. Usopp\nD. Franky\nE. Nami\n").lower()
    if ans2 == "a":
        print("Sorry, this answer is wrong,\n your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)  
    elif ans2 == "b":
        print("sorry zoro is the swords man,\n your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)
    elif ans2 == "c":
        print("usopp is the sniper of the crew,\n your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)
    elif ans2 == "d":
        print("sorry franky is more of a shipwright than a navigator,\n your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)
    elif ans2 == "e":
        one_piece_score += 1
        total_score += 1
        print("Nami is the navigator, correct answer well done,\n your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)
    else:
        print("this is incorrect, sorry")

    ans3 = input("in which arc did the straw hats carry a entire nation from being wiped out ?\nA. East Blue\nB. Sky islands\nC. Alabasta\nD. Elbaph\nE. Marineford\n").lower()
    if ans3 == "a":
        print("Sorry, this answer is wrong, this was the first arc where ther focused on getting members\n your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)  
    elif ans3 == "b":
        one_piece_score += 1
        total_score += 1
        print("technically this is right because they saved the sky islands from being wiped out by eneru but you also could have had alabaster but anyway you get the point,\n your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)
    elif ans3 == "c":
        one_piece_score += 1
        total_score += 1
        print("this is correct luffy and his crew saved alabaster from crocodile but you could have also had sky island anyway you get the point,\n your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)
    elif ans3 == "d":
        print("sorry they did not save the entire of elbaph,\n your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)
    elif ans3 == "e":
        print("sorry they did not save a nation in marineford,\n your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)
    else:
        print("this is incorrect, sorry")

    print("\n\nMedium Mode\n\n")

elif willing == "n":
    print("There are more questions about other animes coming up so you can do them\n")
else:
    print("Input not recognised, please try again on the next anime.")

    ## unfinished work will be updated if not done yet
