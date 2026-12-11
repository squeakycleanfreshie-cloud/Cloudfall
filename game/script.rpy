define b = Character("Beau", color="#FFB35C")
define m = Character("Miles", color="#FFB35C")
define c = Character("Cooper", color="#FFB35C")
define be = Character("Bennett", color="#FFB35C")
define a = Character("Astrid")

image menu = Transform("menu.png", xysize=(config.screen_width, config.screen_height), fit="fill")

define slow_melt = ImageDissolve(Image("MVN Transitions/maps/Melt/MVNMelt05.png"), 6.0, 4.0)
define Turbulence = ImageDissolve(Image("MVN Transitions/maps/Perlin/MVNPerlin01.png"), 2.0, 8)

define config.default_text_cps = 20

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
    m "Your eyes feel glued shut"
    m "You try to open them, but light blasts them"

    return

