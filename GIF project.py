#GIF PROJECT!
import imageio.v3 as iio

filenames = ['Dripping paint (1).png', 'Dripping paint (2).png']
images = [ ]

for filename in filenames:
  images.append(iio.imread(filename))
iio.imwrite('Dripping_Paint.gif', images, duration = 500, loop = 0) 