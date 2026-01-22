from pyfiglet import Figlet
import sys
from random import randint
figlet = Figlet()
fonts = figlet.getFonts()
correct_flags = ['-f', '--font']
if len(sys.argv) == 1:
    l_fonts = fonts
    num_fonts = int(len(l_fonts))
    number = randint(0, num_fonts)
    font_style = l_fonts[number]
    figlet.setFont(font=font_style)
    text = input("Input: ")
    print(figlet.renderText(text))

elif len(sys.argv) == 3:
    l_flags = correct_flags
    l_fonts = fonts
    font_style = sys.argv[2].lower().strip()
    if sys.argv[1] in l_flags and font_style in l_fonts:
        text = input("Input: ")
        figlet.setFont(font=font_style)
        print(figlet.renderText(text))
    else:
        sys.exit("Invalid usage")
else:
    sys.exit("Invalid usage")
