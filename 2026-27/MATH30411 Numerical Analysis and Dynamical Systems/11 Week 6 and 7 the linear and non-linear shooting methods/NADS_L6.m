lshoot('fnmtest1',0,1,1)
% c2 = -0.522097
% See the Lecture 6 Handout for more on this example.

lshoot('rod2',0,40,10);
% c1 = (200 - 62.5326)/(50.7682 - 62.5326)
% c2 = 12.685

nlshoot_int('cable',0,20,48);
% -0.242311

nlshoot('cable',0,20,48,20,0.001);