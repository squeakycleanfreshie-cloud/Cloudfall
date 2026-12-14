# character definitions
define b = Character("Beau", color="#FFB35C")
define m = Character("Miles", color="#FFB35C")
define c = Character("Cooper", color="#FFB35C")
define be = Character("Bennett", color="#FFB35C")
define a = Character("Astrid")
define ar = Character("Arlo")
define ma = Character("Marty")
define s = Character("Sheryl")
define t = Character("Tim")

# image fit to screen
image menu = Transform("menu.png", xysize=(config.screen_width, config.screen_height), fit="fill")

# transitions
define slow_melt = ImageDissolve(Image("MVN Transitions/maps/Melt/MVNMelt05.png"), 6.0, 4.0)
define Turbulence = ImageDissolve(Image("MVN Transitions/maps/Perlin/MVNPerlin01.png"), 2.0, 8)

# typewriter animation for text
define config.default_text_cps = 20

# variables
default astrid_relationship = 5
default arlo_relationship = 5
default arlo_dinner = False
default hobbies = "reading"
default dinner = "pasta"
default s1 = "cheese"
default s2 = "lettuce"
default s3 = "tomato"
default rate = 0

# the game starts here
label start:
    $ preferences.text_cps = 20
    scene menu
    scene summer4 with Turbulence
    b "we used to be best friends"
    b "we would always hang out, go places, do things"
    b "he was so kind to me."
    b "but I was not so kind to him. In the end at least."
    b "I had demons on my back, whispering in my ear, telling me what to do."
    b "I could have ignored it"
    nvl clear
    b "but I didn't"
    b "I followed their instructions, no matter how mean they were."
    b "and in the end, it turned on me."
    b "I ended up the one alone, by myself."
    b "and that was the end of me"
    scene summer1 with slow_melt
    $ preferences.text_cps = 50
    a "Miles get up!"
    "Your eyes feel glued shut"
    "You try to open them, but light blasts them"
    a "We have to work on the farm!"
    a "This is your new life."
    m "I don't want a new life!"
    a "Well you're going to have to get used to it."
    m "This is so unfair"
    "You slowly submit to her"
    "She leads you outside."
    a "Okay Miles, I'm going to get you to milk Peaches."
    m "Who is Peaches?"
    a "Our cow!"
    m "Ew."
    a "If you're gonna give me that attitude, I don't think you're going to survive on this farm."
    a "And this is only your first day."
    m "Agh. Just let me get this done and over with."
    jump milking_explaination

label milking_explaination:
    a "So you're gonna wanna get the milk bucket from the kitchen."
    a "Then you're gonna pinch the edge of the teat and squeeze downward"
    a "but make sure to not collect the first few squeezes, because that's where all the bacteria is."
    a "You got that?"
    menu:
        "Yes":
            a "Good. Now go do it."
            jump milking

        "No":
            $ astrid_relationship -= 1
            a "If you're moving this slow, we are {i}not{/i} going to get along."
            a "I'm going to repeat it again..."
            jump milking_explaination

label milking:
    "Astrid walks away to go work on something else, and you go over to the kitchen"
    "There are two things that could be a milk bucket"
    "Which one do you pick?"
    menu:
        "The Stainless Steel Bucket":
            "You take the stainless steel bucket and follow Astrid's instructions"
            "You squeeze the teat, making sure the first few squirts don't end up in the bucket."
            "Then you milk Peaches until there is no milk left."
            "You walk back inside, and leave the bucket of milk in the kitchen"
            "Astrid is making breakfast."
            a "How was your first time dealing with Peaches?"
            m "Pretty easy actually."
            "You point at the bucket of milk."
            a "Good job! I'm going to finish making breakfast."
            "She finishes making breakfast, and you both sit down at the table"
            jump breakfast
        "The plastic Bucket":
            "You take the plastic bucket and follow Astrid's instructions"
            "You squeeze the teat, making sure the first few squirts don't end up in the bucket."
            "Then you milk Peaches until there is no milk left."
            "You walk back inside, and leave the bucket of milk in the kitchen"
            "Astrid is making breakfast."
            a "How was your first time dealing with Peaches?"
            m "Pretty easy actually."
            "You point at the bucket of milk"
            "Astrid's facial expression goes from happy to annoyed"
            a "You used the bin to get the milk!"
            m "Oh. Sorry."
            a "It's alright. We will just have no milk this morning."
            "She finishes making breakfast, and you both sit down at the table"
            jump breakfast

label breakfast:
    a "I made eggs. Straight from the farm!"
    m "Thanks."
    "You eat your eggs."
    "They taste good."
    "Your new life on this farm might not be the worst."
    m "So. Do I have to go to school here?"
    m "Is there even a school in the area?"
    a "Yes. Katoomba High School is a 1 hour drive."
    m "That's so far."
    a "Don't worry, I won't need to drive you. There is a bus!"
    m "Great."
    m "But I'm 17. I don't need to go to school anymore."
    m "I would rather just work on the farm."
    a "Oh Miles. You have just got here. You probably want to hang out with people your own age, not your auntie!"
    m "I mean, I miss my old home."
    a "I understand. I would too. But in life, hard things happen. And we have to get through them."
    m "Okay."
    a "So are you ready for school tomorrow? Do you have everything you need?"
    m "I guess. I might need some more pens or books."
    a "I can take you today."
    m "Thanks."
    a "Life here is going to be hard. But you will enjoy it."
    m "Thanks... I guess."
    "You finish your eggs, fried sunny side up."
    "She didn't give you a choice how you had them."
    a "I'm going to finish some jobs. What do you think about meeting at 12:00 to go to the general store to get your stuff?"
    m "Sounds good."
    a "You can entertain yourself in the meantime."
    "You walk outside. What do you do?"
    menu:
        "Go on a hike":
            $ arlo_relationship += 1
            $ arlo_dinner = True
            "You walk outside and just keep walking to the trail entry"
            scene summer6 with fade
            "You walk through the trails."
            "You try to look on the bright side about this new life."
            "Katoomba is really nice. There might not be much here, but you can live with it"
            "Hopefully at school tomorrow, you can find some friends."
            "While walking, you come to an intersection. There is a large rock, and a boy lies on it, tanning."
            "He hears you step, and turns around"
            ar "You scared me!"
            ar "It's not often someone walks around here"
            ar "But hey"
            m "Hi."
            m "My name's Miles. I just moved in."
            ar "Do you want to chill here?"
            m "Sure."
            ar "So. What moved you to Katoomba?"
            "Arlo is friendly and kind. You feel like you want to open up to him, like you trust him"
            m "My mum died."
            ar "Oh, man... I'm so sorry."
            m "Nah, it's alright. It happened a while ago."
            m "Ever since I have just been in and out of different relatives, but nothing really worked out"
            m "Until my aunt offered to take me."
            ar "That's cool."
            ar "I have lived here my whole life."
            ar "Katoomba is a tiny town. It is good to have someone my age in the area."
            m "Are there any other people nearby?"
            ar "No. The nearest town is 1 hour away, near Katoomba school"
            m "So does that mean you're by yourself most of the time?"
            ar "Yeah. It gets lonely."
            ar "So. What are your hobbies?"
            $ hobbies = renpy.input("What are your hobbies?").strip() or "reading"
            m "I like [hobbies]"
            ar "That's cool. I like reading and cooking."
            m "What are your favourite books?"
            ar "Right now, I'm reading A Thousand Splendid Suns, and it is incredible"
            m "I have read that too! You haven't finished it yet, right?"
            ar "No.."
            m "Just wait, it gets so good."
            ar "Yeah, and my other favourite book is probably Wuthering Heights."
            m "I haven't read it. What is it about?"
            ar "So basical-"
            "His phone rings, his mum calling him. He picks up the phone and answers it"
            ar "Hey mum."
            ar "Okay, I'm so sorry, I'm just with Miles."
            ar "Miles is Astrid's nephew."
            ar "Thank you mum, I will ask him. See you."
            "He hangs up the phone."
            ar "My mum wants me back home."
            ar "But do you and Astrid want to come to ours for dinner?"
            m "I will ask Astrid, but sure!"
            ar "Bye!"
            "Arlo packs up his sunscreen, book and towel in his tote and rushes off."
            "You walk back home, and it is 11:00. The time went really quickly."
            scene summer1 with fade
            "You have an hour, so you decide to just read. There isn't a TV in your new home, or any wifi."
            jump read

        "Help Astrid with Work":
            $ astrid_relationship += 1
            "You run over to Astrid"
            m "Can I help you on the farm?"
            a "It's good to see you care Miles!"
            a "But right now I'm cleaning up Peaches' area."
            a "It is pretty gross. Are you sure you want to help?"
            menu:
                "Yeah!":
                    $ astrid_relationship += 1
                    m "I will still help!"
                    a "Amazing!"
                    "She hands you a pair of gloves and a trash bag"
                    a "Let's get cleaning."
                    "You and her clean Peaches' enclosure. She moos while you do it."
                    a "She is very loud today!"
                    m "What does that mean?"
                    a "Means she's lonely. At least that's what I think it means."
                    m "Can we get her a friend?"
                    a "I was thinking about it. I couldn't handle everything by myself, but now that you're around, maybe?"
                    "You finish cleaning."
                    a "Now I can take you to the general store!"
                    m "Great."
                    jump store_visit

                "Umm..Maybe not":
                    m "Maybe not. I'm sorry auntie."
                    a "It is fine!"
                    "You walk away, and spend the rest of the time in your room, reading."
                    jump read

        "Read your book":
            jump read

label read:
    "You walk over to your room, and there are a few books on your desk."
    "Astrid must have gotten them."
    menu:
        "Pride and Prejudice":
            "You read the first chapter."
            "Mrs. Bennet excitedly tells her husband that a rich young bachelor has rented Netherfield Park."
            "She wants Mr. Bennet to visit him first, so he'll meet their daughters."
            "Mr. Bennet teases her the whole way through."
        "Dune":
            "You read the first chapter."
            "Paul Atreides, a teenage heir, is days from leaving his home planet for the desert world of Arrakis."
            "A Bene Gesserit Reverend Mother comes to test him."
            "She holds a poison needle to his neck and makes him put his hand in a box of pain."
            "If he pulls out, he dies."
        "1984":
            "You read the first chapter."
            "Winston Smith slips into his apartment building on a cold April day."
            "Posters of Big Brother watch him everywhere, and the telescreen in his flat can't be turned off."
            "He hides in an alcove and starts a diary, which is a crime."
    "You finish the first chapter and look at your watch. It is 11:54. You rush over to your Auntie."
    a "Hey Miles!"
    m "Hi!"
    if arlo_dinner:
        m "I saw the neighbour."
        a "Arlo?"
        m "Yeah. He is nice."
        a "Yeah. His mum is always trying to invite me to dinner."
        m "Oh yeah, about that... I said we would go to dinner with them."
        a "Great."
        jump store_visit_drive
    else:
        jump store_visit

label store_visit:
    a "Also, the next door neighbour invited us for dinner."
    a "You will get to meet Arlo."
    m "Who's that?"
    a "Their son. He's the same age as you, I think."
    m "Cool. Hopefully he likes me."
    jump store_visit_drive

label store_visit_drive:
    "You hop in the car with Astrid, and you drive to the general store."
    "It is 30 minutes away."
    "Everything in this town is so far away."
    a "What do you want to listen to?"
    a "We have radio, or radio!"
    "She laughs, but you don't find the joke funny"
    m "I guess we will just put on the radio."
    a "Good choice."
    "She puts on the radio. It is country music"
    "You hate country music."
    m "I changed my mind. Can we just listen to no music?"
    a "But I like this song.."
    m "Fine. But after this song can we turn it off?"
    a "Fine."
    "The car ride goes okay. Nothing much happens."
    "You arrive at the general store."
    "It is an old store. One that you would normally just drive past, thinking it was someone's house"
    m "What does this place sell?"
    a "Everything."
    "You walk inside, and Astrid knows the owner well."
    ma "Hey Astrid! How you been goin'"
    "He has a thick East London accent."
    a "Good Marty, haven't seen you in a while. How have you been?"
    ma "Just work. Not much to talk 'bout."
    ma "But what brings you 'ere? And who is that standing next to you?"
    a "This is Miles, my nephew."
    a "Say hello Miles."
    m "Hi."
    ma "'Ello Miles!"
    a "We came over to get some notebooks for school."
    a "He starts tomorrow."
    ma "T'at's great! I just got some new stationery in!"
    ma "And we don't normally get new stuff like dat in!"
    a "Great. We will go look for it."
    "The conversation with Marty ends."
    a "Feel free to get some snacks."
    "You walk around the store."
    "It is like a local corner store. There is lots of stuff, it's just all a little bit old."
    "You spot the stationery at the back. You pick up a few notebooks and pens."
    "You then try to find something else."
    "Nothing really catches your eye."
    "You walk back over to Astrid."
    m "I found the books. I couldn't find anything else."
    a "Okay. Just let me look for 5 minutes more."
    "You follow your auntie around the store. She picks up some ingredients."
    a "What do you want for dinner?"
    $ dinner = renpy.input("What do you want for dinner tomorrow?").strip() or "pasta"
    a "Good choice. Hopefully the store has the ingredients for that."
    "Astrid picks up the ingredients for [dinner]"
    "You suddenly realise how lucky you are to be with a family member like Astrid."
    "So far, she is kind and caring. She gives you freedom, and isn't controlling."
    "She is just really nice."
    "She finishes getting stuff, and hands all of the ingredients to Marty"
    ma "Just that?"
    a "Yes."
    "You realise you're still holding the notebooks and pens, and also hand them over."
    ma "Good choice."
    "While Marty counts up all the prices, someone else walks into the store."
    if arlo_dinner:
        "It is Arlo, with his mum."
        "This town must be really small."
        m "Hey Arlo"
        ar "Hey!"
        m "Do you know how many people live in this town?"
        ar "Like... 10 households?"
        m "What?"
        m "This town is tiny."
        ar "What do you mean? What was it like where you used to live?"
        m "I used to live in Melbourne, so like 5 million people."
        ar "I have never been far outside of Katoomba."
        ar "The most I have been is like 3 hours out of Katoomba."
        m "Really?"
        m "Why not?"
        ar "My mum doesn't like cities. I don't know why."
        m "Hmm."
        m "Have you ever thought about what you want to do after school?"
        ar "I mean... I'm going to have to work on the farm. I don't really have a choice."
        m "Is that what you want to do?"
        ar "Not at all."
        m "Oh."
        m "Are your parents strict?"
        ar "Yes. I'm 17, but I get treated like I'm 13."
        ar "So many rules."
        m "That's so unfair"
        ar "Yeah."
        m "Have you ever even considered leaving though? You don't have to stay."
        ar "No. I do have to stay."
        ar "No matter how strict my mum is, she will fall apart without me."
        ar "And my dad won't help her."
        m "Oh."
        m "That's tough."
        s "Come on Arlo! We have to go prepare for dinner!"
        m "See you at dinner tonight!"
        ar "Bye!"
        "Arlo gets pulled away by his mum"
        jump lunch
    else:
        a "Hey Sheryl!"
        s "Hi Astrid!"
        a "Miles, this is Arlo and Sheryl, our neighbours."
        m "Hello."
        ar "Hi."
        a "We are going to have dinner tonight, and you will get to know Arlo."
        m "Great."
        "Sheryl and Astrid have a little conversation, while Arlo and you look at each other awkwardly."
        "Sheryl and your auntie finish their conversation and they continue shopping."
        jump lunch

label lunch:
    "You and Astrid drive home. It is 1:30 by the time you get back."
    a "Lunch time."
    a "What do you want in your sandwich?"
    $ s1 = renpy.input("First Ingredient:").strip() or "cheese"
    $ s2 = renpy.input("Second Ingredient:").strip() or "lettuce"
    $ s3 = renpy.input("Third Ingredient:").strip() or "tomato"
    "Astrid finds the ingredients. She puts them on the kitchen counter"
    a "Feel free to make it yourself."
    "You get two slices of bread."
    menu:
        "Add butter":
            "You add some butter to both slices"
        "Add mayo":
            "You add some mayonnaise to both slices"
        "Add nothing":
            "You like your bread plain."
    "You then add the [s1]"
    "Top it with [s2]"
    "And add a little bit of [s3], but not too much"
    a "That looks delicious Miles."
    m "Thanks!"
    "You eat your masterpiece of a sandwich. It tastes pretty good."
    "Astrid puts pineapple and Vegemite on her sandwich."
    m "That looks..."
    menu:
        "Disgusting":
            $ astrid_relationship += 1
            m "That looks disgusting!"
            a "What do you mean? You have got the sweet pineapple with the salty Vegemite. It's the perfect combo!"

        "Delicious":
            m "That looks delicious."
            a "Thanks. Most people would hate this combination."
    "You wait for Astrid to finish her lunch. She is a slower eater than you."
    "She finishes, and tells you to chill for a while until 4:00 when you will walk over for dinner."
    "You have 2 hours. You decide to have a nap."
    "..."
    a "Miles, wake up! We have to go. We are late!"
    m "What?"
    a "Jeez you are always asleep aren't you."
    "You put on a nice shirt and rush over to Astrid"
    a "We are going to have to drive! We don't have time"
    m "Why are we late?"
    a "Because both of us decided to fall asleep! And I was supposed to be working on the farm."
    "You hop in the car and drive over. It is 5:12. You are an hour and 12 minutes late!"
    "The drive is 6 minutes."
    "You and Astrid knock on the door of their house."
    "Their house is slightly smaller than yours. But it looks a lot newer."
    s "Hey Guys!"
    t "Hello."
    a "Hi Sheryl!"
    "Sheryl welcomes you into her house, and you all sit down in their living room."
    a "I'm so sorry we are late! We both fell asleep."
    s "Oh it is fine."
    "Arlo's dad seems to be very quiet and shy"
    s "Why don't you invite Miles to your room, Arlo?"
    ar "Sure."
    ar "Hey Miles."
    m "Hi."
    ar "See. My mum literally treats me like a kid."
    menu:
        "That's so unfair":
            $ arlo_relationship += 1
            m "That's so unfair!"
            ar "Tell me about it."
        "I mean, I didn't really notice it":
            m "I mean, I didn't really notice it."
            ar "What do you mean? She literally told me to 'go to my room'."
            ar "I'm not 12, I'm 17."
            m "I mean, I guess."
    ar "Want to play a game?"
    m "Depends."
    ar "You can choose the game."
    m "Bet."
    menu:
        "Truth or Dare":
            ar "Ohh, good choice."
            jump truth_or_dare
        "Poker":
            ar "Can we please play truth or dare? I don't really have anything to use as poker chips."
            m "Fine."
            jump truth_or_dare
        "Cheat":
            ar "What is this game?"
            m "You know, like bullsh!t."
            ar "I forgot to add a little rule."
            ar "If I don't know it, we can't play it."
            m "I can teach you."
            ar "Can we just play truth or dare?"
            m "Fine. I guess I don't get a choice either way."
            "You and him laugh together."
            jump truth_or_dare

label truth_or_dare:
    ar "Do you want to go first?"
    m "Sure."
    m "Truth or Dare?"
    ar "Truth"
    m "What is something you have never told anybody?"
    # TODO: replace with Arlo's actual secret
    ar "I like guys."
    m "What?"
    ar "Yeah."
    m "Same!"
    ar "No way."
    m "Have you thought about telling your mum?"
    ar "Hell no!"
    ar "She is as right wing as the rightest wings go."
    m "What? I would never know."
    ar "Yeah. Just wait till she brings it up at dinner."
    m "Oh."
    m "Do you have a boyfriend?"
    ar "No."
    ar "You?"
    m "I used to."
    ar "Okay my turn."
    ar "Truth or Dare?"
    m "Truth"
    ar "Rate me."
    $ rate = renpy.input("Rate Arlo out of 10:", allow="0123456789", length=2).strip()
    $ rate = min(int(rate), 10) if rate else 0
    if rate >= 8:
        $ arlo_relationship += 2
        m "Easy. [rate]/10."
        ar "Wow, okay. Thanks!"
        "There is a sort of tension in the room"
    elif rate >= 5:
        $ arlo_relationship += 1
        m "Solid [rate]/10."
        ar "Fair enough."
    elif rate >= 3:
        m "Um... [rate]/10?"
        ar "Ouch."
    else:
        m "[rate]/10."
        ar "Wow. Okay then."
    "You and Arlo keep talking."
    "This is the end of the game."
    return
