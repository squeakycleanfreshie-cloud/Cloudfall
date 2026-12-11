# character defenitions
define b = Character("Beau", color="#FFB35C")
define m = Character("Miles", color="#FFB35C")
define c = Character("Cooper", color="#FFB35C")
define be = Character("Bennett", color="#FFB35C")
define a = Character("Astrid")

# 
image menu = Transform("menu.png", xysize=(config.screen_width, config.screen_height), fit="fill")

define slow_melt = ImageDissolve(Image("MVN Transitions/maps/Melt/MVNMelt05.png"), 6.0, 4.0)
define Turbulence = ImageDissolve(Image("MVN Transitions/maps/Perlin/MVNPerlin01.png"), 2.0, 8)

define config.default_text_cps = 20
default astrid_relationship = 5

label start:
    $ preferences.text_cps = 20
    scene menu
    scene summer4 with Turbulence
    b "we used to be best freinds"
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
    a "Well your going to have to get used to it."
    m "This is so unfair"
    "You slowly submit to her"
    "She leads you outside."
    a "Okay Miles, I'm going to get you to milk Peaches."
    m "Who is peaches?"
    a "Our cow!"
    m "Ew."
    a "If your gonna give me that attitude, I don't think your going to survive on this farm."
    a "And this is only your first day."
    m "agh. Just let me get this done and overwith."
    jump milking_explaination

label milking_explaination:
    a "So your gonna wanna get the milk bucket from the kitchen."
    a "Then your gonna pinch the edge of the teat and squeese downward"
    a "but make sure to not collect the first few squeeses, because thats where all the bacteria."
    a "You got that?"
    menu:
        "Yes":
            a "good. Now go do it."
            jump milking

        "No":
            $ astrid_relationship -= 1
            a "If your moving this slow, we are {i}not{/i} going to get along."
            a "I'm going to repeate it again..."
            jump milking_explaination

label milking:
    "Astrid walks away to go work on something else, and you go over to the kitchen"
    "There are two things that could be a milk bucket"
    "Which one do you pick?"
    menu:
        "The Stainless Steel Bucket":
            "You take the stainless steel bucket and follow astrids instructions"
            "You squeese the teat, making sure the first few squirts don't end up in the bucket."
            "Then you milk peaches until there is no milk left."
            "You walk back inside, and leave the bucket of milk in the kitchen"
            "Astrid is making breakfast."
            a "How was your first time dealing with peaches?"
            m "Pretty easy actually."
            "You point at the bucket of milk."
            a "good job! I'm going to finish making breakfast."
            "She finishes making breakfast, and you both sit down at the table"
            jump breakfast
        "The plastic Bucket":
            "You take the plastic bucket and follow astrids instructions"
            "You squeese the teat, making sure the first few squirts don't end up in the bucket."
            "Then you milk peaches until there is no milk left."
            "You walk back inside, and leave the bucket of milk in the kitchen"
            "Astrid is making breakfast."
            a "How was your first time dealing with peaches?"
            m "Pretty easy actually."
            "You point at the bucket of milk"
            "Astrids facial expression goes from happy to annoyed"
            a "You used the bin to get the milk!"
            m "oh. sorry"
            a "its alright. We will just have no milk this morning."
            "She finishes making breakfast, and you both sit down at the table"
            jump breakfast
label breakfast:

    return

