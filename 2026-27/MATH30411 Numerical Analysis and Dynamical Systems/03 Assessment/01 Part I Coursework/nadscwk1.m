function [x,y]=nadscwk1(r)

x(1)=0.05;
x(2)=r*0.4+0.3;
x(3)=r*0.3+1.1;
x(4)=pi/2;

y=(1+r)*x.*sin(x);

[x' y']