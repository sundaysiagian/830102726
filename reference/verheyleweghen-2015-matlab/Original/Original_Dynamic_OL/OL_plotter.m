function OL_plotter(t,x,x_SS,u_SS)

    close all
    
    [H,cset,subset] = optimal_measurements();
     
    c = H*x(:,subset)';
    figure()
%     subplot(2,1,1)
%     plot(t,c(1,:)-cset(1))
%     ylabel('\Delta c_1 [-]')
%     xlabel('t [s]')
%     subplot(2,1,2)
    plot(t,c(2,:)-cset(2))
    ylabel('\Delta c_2')
    xlabel('t [s]')
    
    figure()
    p = SS_init_params();
    p.TP1I = p.TP1I + 1;
    [~,jopt] = SS_opt([],[],p);
    j = (x(:,38)+x(:,39)) + 125*x(:,28)+1*x(:,29);
    plot(t,j-jopt)


end