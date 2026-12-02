% Example 3.10
x = 1, y = 1, lam = 1 % initial guess
newt3ex2
x = x + h(1), y = y + h(2), lam = lam + h(3)
edit newt3ex2

x = -1, y = -1, lam = -1 % different initial guess
newt3ex2
x = x + h(1), y = y + h(2), lam = lam + h(3)

% Example 3.11 and 3.12 has two solutions
fplot(@(x) 1-x,[-3.5,3.5])
hold on
fimplicit(@(x,y) x.^2 + y.^2 - 9,[-3.5,3.5])
plot(-1.56,2.56,'gd','LineWidth',2,'MarkerSize',10)
plot(2.56,-1.56,'gd','LineWidth',2,'MarkerSize',10)
xlabel('x values'); ylabel('y values'); title('Example 3.11 and 3.12');
axis([-3.5 3.5 -3.5 3.5]);

% G-J and G-S example with three variables from lecture slides
v = [0 1 1]; i=1;
v = [3-v(2)-v(3)  sqrt(v(3)-v(1)^2)  sqrt(4-v(1)^2-v(2)^2)]; [i v], i=i+1;

v = [0 1 1]; i=1;
x = 3-v(2)-v(3); y = sqrt(v(3)-x^2); v = [x  y  sqrt(4-x^2-y^2)]; [i v], i=i+1;

% Example 3.13 has four solutions
fplot(@(x) 1./x,[-3.5,3.5])
hold on
fimplicit(@(x,y) x.^2 + y.^2 - 9,[-3.5,3.5])
xlabel('x values'); ylabel('y values'); title('Example 3.13');
axis([-3.5 3.5 -3.5 3.5])
% The x values of the true solution are the roots of x^4 - 9x^2 + 1 = 0 and
% the y values are 1 divided by the x values:
xv = roots([1 0 -9 0 1]), yv = 1./xv
plot(xv,yv,'gd','LineWidth',2,'MarkerSize',10)

% Example 3.13
[X,Y] = meshgrid(-3.2:.1:3.2, -3.2:.1:3.2);
S = ( (X.*Y - 1).^2 + (X.^2 + Y.^2 - 9).^2 ) / 2;
surf(X,Y,S);
xlabel('x values'); ylabel('y values'); zlabel('S values'); title('Example 3.13');
figure;
contour(X,Y,S,[0:1:20])
hold on;
fplot(@(x) 1./x,[-3.5,3.5])
fimplicit(@(x,y) x.^2 + y.^2 - 9,[-3.5,3.5])
xlabel('x values'); ylabel('y values'); title('Example 3.13');
axis([-3.5 3.5 -3.5 3.5])
% The x values of the true solution are the roots of x^4 - 9x^2 + 1 = 0 and
% the y values are 1 divided by the x values:
xv = roots([1 0 -9 0 1]), yv = 1./xv
plot(xv,yv,'gd','LineWidth',2,'MarkerSize',10)