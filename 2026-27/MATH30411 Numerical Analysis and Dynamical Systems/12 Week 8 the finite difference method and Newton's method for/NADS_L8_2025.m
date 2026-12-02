y1 = 0.2, y2 = 0.4, y3 = 0.6 % initial guess
newt3ex1
y1 = y1 + h(1), y2 = y2 + h(2), y3 = y3 + h(3)
% edit newt3ex1

% The following will feature at the start of Lecture 9 ...

x = 1, y = 1, lam = 1 % initial guess
newt3ex2
x = x + h(1), y = y + h(2), lam = lam + h(3)
% edit newt3ex2

x = -1, y = -1, lam = -1 % different initial guess
newt3ex2
x = x + h(1), y = y + h(2), lam = lam + h(3)