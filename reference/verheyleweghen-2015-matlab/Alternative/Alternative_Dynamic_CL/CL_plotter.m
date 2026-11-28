function CL_plotter(t,x,x_SS,u_SS)
     close all
    tbz = (-100:0.5:-0.5)';
    t = [tbz;t];
    x = [(x_SS*ones(size(tbz))')';x];
    
     tlim = [min(t) max(t)];
%     
%     [H,cset,subset] = optimal_measurements();
%     c = H*x(:,subset)'; 
%     
%     subplot(2,2,1)
%     hold on
%     plot(t,c(1,:)-cset(1))
%     hold off
%     xlabel('t [s]')
%     ylabel('\Delta c_1 [-]')
%     xlim(tlim)
%       
%     subplot(2,2,2)
%     plot(t,c(2,:)-cset(2))
%     xlabel('t [s]')
%     ylabel('\Delta c_2 [-]')
%     xlim(tlim)
%     
%     subplot(2,2,3)
%     plot(t,x(:,46)) % N
%     xlabel('t [s]')    
%     ylabel('N [-]')
%     xlim(tlim)
%     
%     subplot(2,2,4)
%     plot(t,x(:,49)) % XV1
%     xlabel('t [s]')    
%     ylabel('XV1 [-]')
%     xlim(tlim)
    
%     figure()
%     hold on
%     p = SS_init_params();
%     p.TP1I = p.TP1I + 1;
%     [~,jopt] = SS_opt([],[],p);
     j_opt_alpha_p1 = 6.041011076592996e+03;
     j_opt_beta_p1  = 6.089221783134540e+03;
     
     j = (x(:,38)+x(:,39)) + 10*x(:,28)+11*x(:,29);
     
    loss = [zeros(length(tbz),1);j(length(tbz)+1:end)-j_opt_beta_p1];
    T1 = table(t,loss,'VariableNames',{'X','Y'});
    writetable(T1,'loss.dat','Delimiter','\t') 
    plot(t,loss)
    
    
    figure()
    plot(t,x(:,47)-ones(size(x(:,47)))*x(1,47))
    T2 = table(t,x(:,47)-ones(size(x(:,47)))*x(1,47),'VariableNames',{'X','Y'});
    writetable(T2,'c.dat','Delimiter','\t')   
    
    figure()
    plot(t,x(:,46))
    T3 = table(t,x(:,46),'VariableNames',{'X','Y'});
    writetable(T3,'N.dat','Delimiter','\t')
%     xlabel('t [s]')
%     ylabel('Loss [-]')
%     xlim(tlim)    
end