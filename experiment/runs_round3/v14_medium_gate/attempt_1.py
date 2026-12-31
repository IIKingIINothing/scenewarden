import bpy
for name in ["goal_N_backbar","goal_N_bar","goal_N_net","goal_N_postL","goal_N_postR","goal_N_sideL","goal_N_sideR","goal_N_stayL","goal_N_stayR","hk_N_mid","hk_N_top_L","hk_N_top_R"]:
    o=bpy.data.objects[name]
    if name=='hk_N_mid':
        o.delta_location.y+=2
    else:
        o.location.y+=2
