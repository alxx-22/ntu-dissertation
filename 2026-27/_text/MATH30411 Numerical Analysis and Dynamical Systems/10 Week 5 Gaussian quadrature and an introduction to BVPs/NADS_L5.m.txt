syms x y

f = x^3 + 2*x^2 - 1
% f = -5*x^3 + 22*x^2 - 17.5*x - 354
% f = x^4 - 2*x^2 - 1

Approx = subs(f,-1/sqrt(3)) + subs(f,1/sqrt(3))
True = int(f,-1,1)
Error = abs(True - Approx)

return; % Comment this out to run the rest ...

Q4 = 35*[1 0 -6/7 0 3/35]/8	% a vector containing the coeff’ts of Q4(x).
x = sort(roots(Q4))'		% a vector of the roots of Q4(x) = 0.
c = [0.3479 0.6521 0.6521 0.3479] % the coeff’ts in the formula to 4 d.p..

Approx = sum(c.*(x.^7))     % the approximate integral if f(x) = x^7.
True = int(y^7,y,-1,1)      % the true integral (using y to avoid overwriting x).
Error = abs(True - Approx); % the error will be '0' (but not quite as the c values aren't exact).
double(Error)               % show the error as a decimal.

Approx = sum(c.*(x.^8))     % the approximate integral if f(x) = x^8.
True = int(y^8,y,-1,1)      % the true integral (using y to avoid overwriting x).
Error = abs(True - Approx); % the error will be non-zero.
double(Error)               % show the error as a decimal.