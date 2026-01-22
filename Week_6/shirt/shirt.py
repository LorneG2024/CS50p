import sys
from PIL import Image
from PIL import ImageOps

def main():
    file_ext = (".jpg",".jpeg", ".png")
    if len(sys.argv) != 3:
         sys.exit("Too few command-line arguments")

    elif len(sys.argv) > 3:
         sys.exit("Too many comand-line arguments")

    elif (sys.argv[1].lower().endswith(file_ext) and
          sys.argv[2].lower().endswith(file_ext)):

        format_first = sys.argv[1].lower().rsplit(".", maxsplit=1)
        format_second = sys.argv[2].lower().rsplit(".", maxsplit=1)
        if format_first[1] == format_second[1]:
            shirt_overlay(sys.argv)
        else:
             sys.exit("Input and output have different extensions")


    else:
         sys.exit("Invalid Input")



def shirt_overlay (system_list):
     try:
          with Image.open(system_list[1]) as im, Image.open("shirt.png") as pst:
                    #output_size = (0,0) + pst.size
                    im_resize = ImageOps.fit(im, pst.size)
                    im_resize.paste(pst,pst)
                    im_resize.save(system_list[2])
     except FileNotFoundError:
          sys.exit(f"Could not find {system_list[1]}")

if __name__ == "__main__":
    main()
