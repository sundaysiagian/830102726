function  u = SS_init_u()
% Initialize the u vector containing the inputs and the disturbances

    % Inputs
    Nic    = 1.002616937055502;
    XV1ic  = 1;
    FCP3ic = 348;
    
    u = [Nic; XV1ic; FCP3ic];
end