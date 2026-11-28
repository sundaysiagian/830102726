function OL_plotter(t,x,x_SS,u_SS)

    close all
    p = SS_init_params();
    H = [373.457640163256 -4.94420157569480 -3.14236427453597;];
    cset = 2.939168842595935e+02;
    c = H*[x(:,1),ones(size(x(:,1)))*p.alpha,ones(size(x(:,1)))*p.beta]'; 
    figure()
    plot(t,c-cset);
    ylabel('\Delta c')
    xlabel('t [s]')
    figure()
    plot(c)
end