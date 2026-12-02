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
v=1-xx;

% Compute the first few terms in the summation w(x,t)
w=0.*xx;
for n=1:maxN
   Bn=-2/(n*pi);
   w=w+Bn*sin(n*pi*xx).*exp(-n^2*pi^2*D*tt);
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
