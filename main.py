import os

def main():
    # change the working directory to /images in the project folder
    os.chdir('./images')
    # get the current working directory now
    cwd = os.getcwd()
    # get a list of all the filenames of files in the working directory (/images)
    filenames = os.listdir(cwd)
    # sort the list so image files names are alphabetical
    filenames.sort()

    # testing list of filenames
    print(filenames)

    # add challenge solution here
    counter = 1
    for filename in filenames:
     if filename.endswith('.png'):
            new_name = f'tech{counter:02d}.png'
            os.rename(filename, new_name)
            counter += 1

main()