x = [1 1.3 1.6 1.9 2.2]
y = besselj(0,x)
plot(x,y,'X','MarkerSize',10,'LineWidth',2) % Plot all five data points
hold on; grid on; 
plot([1.5 1.5],[0 0.9],'--')

x_plot = 0.9:0.0001:2.3; % x values for plots

% Let's estimate the y value at x = 1.5 ...

c = lipdata(x([1,5]),y([1,5])) % Using the first and fifth data points: is this wise?
yp1 = polyval(c,x_plot); plot(x_plot,yp1,'r--','LineWidth',2) % Straight line through two data points
plot(x([1,5]),y([1,5]),'rX','MarkerSize',10,'LineWidth',2) % Highlight the two we're using in red
title('Using the first and fifth data points: is this wise?')
pause;

clf; % Clear the figure
plot(x,y,'X','MarkerSize',10,'LineWidth',2) % Plot all five data points
hold on; grid on; 
plot([1.5 1.5],[0 0.9],'--')

c = lipdata(x(2:3),y(2:3)) % Using the second and third data points is a better idea, maybe?
yp1 = polyval(c,x_plot); plot(x_plot,yp1,'r--','LineWidth',2) % Straight line through two data points
plot(x(2:3),y(2:3),'rX','MarkerSize',10,'LineWidth',2) % Highlight the two we're using in red
title('Using the second and third data points is a better idea, maybe?')
pause;

c = lipdata(x(2:4),y(2:4)) % Using the second, third and fourth data points
yp2 = polyval(c,x_plot); plot(x_plot,yp2,'m--','LineWidth',2) % Quadratic through three data points
plot(x(2:4),y(2:4),'mX','MarkerSize',10,'LineWidth',2) % Highlight the three we're using in light blue
title('Quadratic through three data points')
pause;

c = lipdata(x(2:5),y(2:5)) % Using the second to fifth data points (four of them)
yp3 = polyval(c,x_plot); plot(x_plot,yp3,'g--','LineWidth',2) % Cubic through four data points
plot(x(2:5),y(2:5),'gX','MarkerSize',10,'LineWidth',2) % Highlight the four we're using in green
title('Cubic through four data points')
pause;

figure; % Ten random equispaced data points ...
x = [1:1:10]
y = rand(1,10)
c = lipdata(x,y)
x_plot = 0:0.0001:11;
yp = polyval(c,x_plot); plot(x_plot,yp,'r--','LineWidth',2)
hold on; grid on; plot(x,y,'X','MarkerSize',10,'LineWidth',2)
title('Ten random equispaced data points')
axis([0.9 10.1 -1 1.5])
pause;

figure; % Twenty random equispaced data points ...
x = [1:1:20]
y = rand(1,20)
c = lipdata(x,y)
x_plot = 0:0.0001:21;
yp = polyval(c,x_plot); plot(x_plot,yp,'r--','LineWidth',2)
hold on; grid on; plot(x,y,'X','MarkerSize',10,'LineWidth',2)
title('Twenty random equispaced data points')
axis([0.9 20.1 -10 10])