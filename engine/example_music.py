from motiv import *
# paycheck, D minor: i VI III VII
make('mp.wav',37,2,[(0,'m'),(8,'M'),(3,'M'),(10,'M')],[(0,3.4,0),(4,12,1),(12,20,2),(20,28,3),(28,30.2,0),(30.2,31.5,4),(31.5,32.9,5),(33,36,3)],[12,20,31.5,33],(36,3,'M'),seed=5)
mix('mp.wav','d_sfx.wav','v4.mp4','one-more-trey-same-paycheck.mp4',37)
# burger, E minor: VI III VII i
make('mb.wav',40,4,[(8,'M'),(3,'M'),(10,'M'),(0,'m')],[(0,8,1),(8,15.3,0),(15.3,18.5,4),(18.6,20,5),(20,24,2),(24,35,3),(35,36.2,0),(36.2,37.2,4),(37.2,39,3)],[18.6,20,24,28,32,37.2],(39,3,'M'),seed=11)
mix('mb.wav','b_sfx.wav','v2.mp4','one-more-trey-burger-story.mp4',40)
