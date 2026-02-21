import imageio.v3 as iio

filenames = [
    'collection-of-images/30nitesofcode/chicklet1.png',
    'collection-of-images/30nitesofcode/chicklet2.png',
    'collection-of-images/30nitesofcode/chicklet3.png',
    'collection-of-images/30nitesofcode/chicklet4.png'
]

images = []

for filename in filenames:
    images.append(iio.imread(filename))

iio.imwrite('team.gif', images, duration=0.5, loop=0)