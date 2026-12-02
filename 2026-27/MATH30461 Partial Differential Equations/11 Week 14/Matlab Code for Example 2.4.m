% Parameters
maxN=10;
D=0.05;

% Set up some ranges of x and t to plot over
x=0:0.01:1;
t=0:0.2:10;

% Convert vectors x and t to matrices for convenience
x=x';
xx=repmat(x,1,numel(t));
tt=repmat(t,numel(x),1);

% Solution for v(x)
v=1+xx.*(cos(tt)-1);

% Compute the first few terms in the summation w(x,t)
w=0.*xx;
for n=1:maxN
   An=(2/(n*pi))*((-1)^n-1-(-1)^n/(1+n^4*pi^4*D^2));
   Bn=An*exp(-D*n^2*pi^2*tt)+2/(n*pi*(1+n^4*pi^4*D^2))*(-1)^n*(cos(tt)-n^2*pi^2*D*sin(tt));
   w=w+Bn.*sin(n*pi*xx);
end

% Reconstruct u
u=v+w;

% Plot the answer
figure(1);
mesh(xx,tt,u);
xlabel('x');
ylabel('t');
zlabel('u');
colormap(turbo);
