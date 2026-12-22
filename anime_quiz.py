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
        print("Sorry, this answer is wrong, your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)  
    elif ans1 == "b":
        one_piece_score += 1
        total_score += 1
        print("Correct, well done you got this point, your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)
    elif ans1 == "c":
        print("sorry this is wrong, joyboy was once the king technically but not anymore, your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)
    elif ans1 == "d":
        print("sorry this is wrong, imu is not the king of the pirates, your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)
    elif ans1 == "e":
            print("sorry this is wrong, zoro is not the king of the pirates, he is luffy's first mate, your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)
    else:
        print("this is incorrect, sorry")

    ans2 = input("Who is the navigator of Luffy's crew ?\nA. Vinsmoke Sanji\nB. Roanoa Zoro\nC. Usopp\nD. Franky\n").lower()
    if ans1 == "a":
        print("Sorry, this answer is wrong, your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)  
    elif ans1 == "b":
        one_piece_score += 1
        total_score += 1
        print("Correct, well done you got this point, your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)
    elif ans1 == "c":
        print("sorry this is wrong, joyboy was once the king technically but not anymore, your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)
    elif ans1 == "d":
        print("sorry this is wrong, imu is not the king of the pirates, your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)
    elif ans1 == "e":
            print("sorry this is wrong, zoro is not the king of the pirates, he is luffy's first mate, your current score for this section is: ", one_piece_score, "And your total score is: ", total_score)
    else:
        print("this is incorrect, sorry")

elif willing == "n":
    print("There are more questions about other animes coming up so you can do them\n")
else:
    print("Input not recognised, please try again on the next anime.")

    ## unfinished work will be updated not done yet
